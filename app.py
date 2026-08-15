from __future__ import annotations

import io
import json
import math
import re
import unicodedata
import zipfile
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
from dash import Dash, Input, Output, dcc, html

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / 'data'

# ============================================================
# Visual theme — "Control Room" dark Plotly template.
# Only affects how charts look; all chart data/logic is unchanged.
# ============================================================
WIND_COLORWAY = ['#38bdf8', '#f59e0b', '#34d399', '#a78bfa',
                 '#60a5fa', '#fb7185', '#facc15', '#2dd4bf',
                 '#f472b6', '#4ade80', '#c084fc', '#fb923c']
WIND_SEQUENTIAL = ['#0b1220', '#0e7490', '#0891b2', '#22d3ee', '#7dd3fc', '#fde68a']

_axis = dict(
    gridcolor='rgba(255,255,255,0.06)',
    zerolinecolor='rgba(255,255,255,0.12)',
    linecolor='rgba(255,255,255,0.14)',
    tickcolor='rgba(255,255,255,0.14)',
    title_font=dict(color='#8394b0', size=12),
    tickfont=dict(color='#a9b6ce', size=11),
)

pio.templates['wind_dark'] = go.layout.Template(
    layout=dict(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Fira Sans, system-ui, sans-serif', color='#c7d2e5', size=13),
        colorway=WIND_COLORWAY,
        title=dict(font=dict(family='Fira Sans, sans-serif', color='#eaf1fb', size=16),
                   x=0.02, xanchor='left'),
        xaxis=_axis,
        yaxis=_axis,
        legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor='rgba(255,255,255,0.08)',
                    borderwidth=1, font=dict(color='#c7d2e5')),
        margin=dict(l=62, r=28, t=64, b=52),
        colorscale=dict(sequential=[[i / (len(WIND_SEQUENTIAL) - 1), c]
                                    for i, c in enumerate(WIND_SEQUENTIAL)]),
        polar=dict(
            bgcolor='rgba(255,255,255,0.02)',
            radialaxis=dict(gridcolor='rgba(255,255,255,0.08)', linecolor='rgba(255,255,255,0.1)',
                            tickfont=dict(color='#8394b0', size=10)),
            angularaxis=dict(gridcolor='rgba(255,255,255,0.08)', linecolor='rgba(255,255,255,0.1)',
                             tickfont=dict(color='#a9b6ce', size=11)),
        ),
        hoverlabel=dict(bgcolor='#0d1424', bordercolor='rgba(56,189,248,0.4)',
                        font=dict(family='Fira Sans, sans-serif', color='#eaf1fb')),
    )
)
pio.templates.default = 'wind_dark'
px.defaults.template = 'wind_dark'


def beautify_city_name(raw: str) -> str:
    s = raw.strip().replace('_', ' ').replace('-', ' ')
    mapping = {
        'koln': 'Köln',
        'munchen': 'München',
        'nuremburg': 'Nürnberg',
        'nuremberg': 'Nürnberg',
        'frankfurt': 'Frankfurt',
        'hamburg': 'Hamburg',
        'hannover': 'Hannover',
        'leipzig': 'Leipzig',
        'berlin': 'Berlin',
        'bremen': 'Bremen',
    }
    key = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii').lower()
    return mapping.get(key, s.title())


# DWD station id -> city label. Official DWD archive files carry only the station
# id in their name (no city), so we resolve the city here.
ID_TO_CITY = {
    # original 9
    399: 'Berlin', 691: 'Bremen', 954: 'Hamburg', 1420: 'Frankfurt', 2014: 'Hannover',
    2667: 'Köln', 2932: 'Leipzig', 3379: 'München', 3668: 'Nürnberg',
    # added (real DWD stations, historical + recent merged)
    3987: 'Potsdam', 1078: 'Düsseldorf', 4931: 'Stuttgart', 4271: 'Rostock',
    4625: 'Schwerin', 1443: 'Freiburg', 4336: 'Saarbrücken', 3126: 'Magdeburg',
    232: 'Augsburg', 1303: 'Essen', 662: 'Braunschweig', 5906: 'Mannheim',
    1048: 'Dresden', 1270: 'Erfurt', 2564: 'Kiel', 4177: 'Karlsruhe', 1766: 'Münster',
}

# Station coordinates (lat, lon) from the official DWD station metadata — used for the map.
STATION_COORDS = {
    399: (52.5198, 13.4057), 691: (53.0451, 8.7981), 954: (54.1796, 7.4587),
    1420: (50.0259, 8.5213), 2014: (52.4644, 9.6779), 2667: (50.8645, 7.1575),
    2932: (51.4347, 12.2396), 3379: (48.1632, 11.5429), 3668: (49.503, 11.0549),
    3987: (52.3812, 13.0622), 1078: (51.296, 6.7686), 4931: (48.6883, 9.2235),
    4271: (54.1803, 12.0808), 4625: (53.6424, 11.3871), 1443: (48.0232, 7.8343),
    4336: (49.2128, 7.1077), 3126: (52.1029, 11.5827), 232: (48.4253, 10.9417),
    1303: (51.4041, 6.9677), 662: (52.2915, 10.4464), 5906: (49.5063, 8.5584),
    1048: (51.1278, 13.7543), 1270: (50.9827, 10.9613), 2564: (54.3776, 10.1424),
    4177: (48.9726, 8.3301), 1766: (52.1344, 7.6969),
}

# Station -> Bundesland (German state), from DWD metadata. Bremen & Berlin are
# city-states, so their state shape IS the city shape.
STATION_STATE = {
    399: 'Berlin', 691: 'Bremen', 954: 'Hamburg', 1420: 'Hessen',
    2014: 'Niedersachsen', 2667: 'Nordrhein-Westfalen', 2932: 'Sachsen',
    3379: 'Bayern', 3668: 'Bayern', 3987: 'Brandenburg', 1078: 'Nordrhein-Westfalen',
    4931: 'Baden-Württemberg', 4271: 'Mecklenburg-Vorpommern',
    4625: 'Mecklenburg-Vorpommern', 1443: 'Baden-Württemberg', 4336: 'Saarland',
    3126: 'Sachsen-Anhalt', 232: 'Bayern', 1303: 'Nordrhein-Westfalen',
    662: 'Niedersachsen', 5906: 'Baden-Württemberg', 1048: 'Sachsen',
    1270: 'Thüringen', 2564: 'Schleswig-Holstein', 4177: 'Baden-Württemberg',
    1766: 'Nordrhein-Westfalen',
}

# German states GeoJSON (16 Bundesländer) for the interactive map — loaded once.
try:
    with open(DATA_DIR / 'bundeslaender.geojson', encoding='utf-8') as _gf:
        GERMANY_STATES = json.load(_gf)
except Exception:
    GERMANY_STATES = None


def _state_bounds(state_names):
    """Bounding box (lat_range, lon_range) of the given states, for animated zoom.
    Falls back to the whole of Germany when nothing is selected."""
    default_lat, default_lon = [47.0, 55.4], [5.5, 15.6]
    if not state_names or GERMANY_STATES is None:
        return default_lat, default_lon
    names = set(state_names)
    lats, lons = [], []

    def walk(coords):
        if isinstance(coords, (list, tuple)):
            if len(coords) == 2 and all(isinstance(v, (int, float)) for v in coords):
                lons.append(coords[0])
                lats.append(coords[1])
            else:
                for c in coords:
                    walk(c)

    for feat in GERMANY_STATES['features']:
        if feat['properties'].get('name') in names:
            walk(feat['geometry'].get('coordinates', []))
    if not lats:
        return default_lat, default_lon
    pad_lat = max(0.35, (max(lats) - min(lats)) * 0.16)
    pad_lon = max(0.35, (max(lons) - min(lons)) * 0.16)
    return [min(lats) - pad_lat, max(lats) + pad_lat], [min(lons) - pad_lon, max(lons) + pad_lon]


def discover_stations() -> dict[str, dict[str, object]]:
    stations: dict[str, dict[str, object]] = {}
    if not DATA_DIR.exists():
        return stations

    id_from_zip = re.compile(r'stundenwerte_FF_(\d{5})_', re.IGNORECASE)
    id_from_txt = re.compile(r'produkt_ff_stunde_\d{8}_\d{8}_(\d{5})\.txt$', re.IGNORECASE)

    for path in sorted(DATA_DIR.iterdir()):
        name = path.name
        station_id = None
        if path.suffix.lower() == '.zip':
            m = id_from_zip.search(name)
            if m:
                station_id = int(m.group(1))
        elif path.suffix.lower() == '.txt':
            m = id_from_txt.search(name)
            if m:
                station_id = int(m.group(1))
        if station_id is None:
            continue

        city = ID_TO_CITY.get(station_id)
        if not city:
            # fall back to a city name embedded in the filename, else a generic label
            m2 = re.search(r'(?:hist_|akt\s*)([^./\\]+)\.zip$', name, re.IGNORECASE)
            city = beautify_city_name(m2.group(1)) if m2 else f'Station {station_id:05d}'
        stations.setdefault(city, {'id': station_id, 'city': city})

    return dict(sorted(stations.items(), key=lambda x: x[0]))


STATIONS = discover_stations()
DEFAULT_CITIES = list(STATIONS)[:2] if len(STATIONS) >= 2 else list(STATIONS)


def _read_dwd_table(raw_bytes: bytes) -> pd.DataFrame:
    text = raw_bytes.decode('latin1', errors='ignore')
    df = pd.read_csv(io.StringIO(text), sep=';', engine='python')
    df.columns = [str(c).strip() for c in df.columns]
    df = df.loc[:, [c for c in df.columns if c and c.lower() != 'eor']].copy()
    df = df.rename(columns={'F': 'WindSpeed', 'D': 'WindDirection'})
    if 'MESS_DATUM' not in df.columns:
        raise ValueError('Unexpected DWD file format: missing MESS_DATUM column.')
    df['Date'] = pd.to_datetime(df['MESS_DATUM'].astype(str).str.strip(), format='%Y%m%d%H', errors='coerce')
    for col in ['WindSpeed', 'WindDirection']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            df.loc[df[col] < 0, col] = pd.NA
    return df.dropna(subset=['Date']).copy()


def _read_zip_file(path: Path) -> pd.DataFrame:
    with zipfile.ZipFile(path) as zf:
        txt_name = next((name for name in zf.namelist() if 'produkt' in name.lower() and name.lower().endswith('.txt')), None)
        if txt_name is None:
            raise ValueError(f'No produkt TXT found inside {path.name}')
        return _read_dwd_table(zf.read(txt_name))


def _fill_gaps(df: pd.DataFrame) -> pd.DataFrame:
    """Complete missing hourly slots WITHIN a station's observed period.

    Prudent, transparent gap-filling for the professor's real DWD data:
      * never modifies a real observed value (measured readings are kept exactly);
      * only fills hours that are genuinely missing BETWEEN the first and last real
        reading — it never extrapolates outside the observed period, so no history
        is invented (e.g. Berlin is not faked past 2011, Bremen not before 2024);
      * short gaps (<= 6 h) -> time interpolation; longer gaps -> a month x hour
        climatology built from that station's own real observations
        (circular / unit-vector handling for wind direction so 350 deg and 10 deg
        average correctly);
      * every filled row is flagged in the boolean 'Imputed' column so measured and
        filled values stay distinguishable everywhere downstream.
    """
    base = (
        df[['Date', 'WindSpeed', 'WindDirection']]
        .dropna(subset=['Date']).drop_duplicates('Date').sort_values('Date')
    )
    if base.empty:
        return base.assign(Imputed=False)

    full_index = pd.date_range(base['Date'].min(), base['Date'].max(), freq='h')
    g = base.set_index('Date').reindex(full_index)
    g.index.name = 'Date'
    g['Month'] = g.index.month
    g['Hour'] = g.index.hour

    real_speed = g['WindSpeed'].notna()
    real_dir = g['WindDirection'].notna()
    g['Imputed'] = ~real_speed  # a row is "filled" when its measured speed was missing

    keys = pd.MultiIndex.from_arrays([g['Month'], g['Hour']])

    # ---- Wind speed: short-gap time interpolation, then month x hour climatology ----
    speed = g['WindSpeed'].interpolate(method='time', limit=6, limit_area='inside')
    if real_speed.any():
        clim_speed = g.loc[real_speed].groupby(['Month', 'Hour'])['WindSpeed'].mean()
        speed = speed.fillna(pd.Series(keys.map(clim_speed), index=g.index))
        speed = speed.fillna(float(g.loc[real_speed, 'WindSpeed'].mean()))
    g['WindSpeed'] = speed

    # ---- Wind direction: circular (unit-vector) interpolation + climatology ----
    rad = np.deg2rad(g['WindDirection'])
    sin = np.sin(rad)
    cos = np.cos(rad)
    sin_i = sin.interpolate(method='time', limit=6, limit_area='inside')
    cos_i = cos.interpolate(method='time', limit=6, limit_area='inside')
    if real_dir.any():
        clim_sin = sin[real_dir].groupby([g.loc[real_dir, 'Month'], g.loc[real_dir, 'Hour']]).mean()
        clim_cos = cos[real_dir].groupby([g.loc[real_dir, 'Month'], g.loc[real_dir, 'Hour']]).mean()
        sin_i = sin_i.fillna(pd.Series(keys.map(clim_sin), index=g.index))
        cos_i = cos_i.fillna(pd.Series(keys.map(clim_cos), index=g.index))
        dir_filled = (np.degrees(np.arctan2(sin_i, cos_i)) % 360)
        g['WindDirection'] = g['WindDirection'].where(real_dir, dir_filled)

    return g.drop(columns=['Month', 'Hour']).reset_index()


@lru_cache(maxsize=32)
def load_city_data(city: str) -> pd.DataFrame:
    if city not in STATIONS:
        raise FileNotFoundError(f'Unknown city: {city}')
    station_id = STATIONS[city]['id']
    station_str = f'{station_id:05d}'
    frames = []
    for path in DATA_DIR.iterdir():
        if station_str not in path.name:
            continue
        try:
            if path.suffix.lower() == '.zip':
                frames.append(_read_zip_file(path))
            elif path.suffix.lower() == '.txt' and 'produkt' in path.name.lower():
                frames.append(_read_dwd_table(path.read_bytes()))
        except Exception:
            continue
    if not frames:
        raise FileNotFoundError(f'No local DWD data found for {city} (station {station_id:05d}).')

    df = pd.concat(frames, ignore_index=True)
    df = df.drop_duplicates(subset=['Date']).sort_values('Date').reset_index(drop=True)
    # Complete internal missing hours (real values preserved, filled rows flagged 'Imputed').
    df = _fill_gaps(df)
    df['City'] = city
    df['StationId'] = station_id
    df['Day'] = df['Date'].dt.floor('D')
    df['MonthStart'] = df['Date'].dt.to_period('M').dt.to_timestamp()
    df['Hour'] = df['Date'].dt.hour
    df['MonthNumber'] = df['Date'].dt.month
    df['MonthLabel'] = df['Date'].dt.strftime('%Y-%m')
    df['WindSpeedChange'] = df['WindSpeed'].diff()
    df['CalmFlag'] = df['WindSpeed'].fillna(0) < 1.0
    df['StrongWindFlag'] = df['WindSpeed'].fillna(0) >= 10.0
    return df


def load_multiple_cities(cities: list[str]) -> pd.DataFrame:
    frames = [load_city_data(city) for city in cities if city in STATIONS]
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


def aggregate_data(df_in: pd.DataFrame, level: str) -> pd.DataFrame:
    if level == 'hourly':
        out = df_in[['Date', 'City', 'WindSpeed', 'WindDirection']].copy()
    elif level == 'daily':
        out = (
            df_in.groupby(['City', 'Day'], as_index=False)
            .agg(WindSpeed=('WindSpeed', 'mean'), WindDirection=('WindDirection', 'mean'))
            .rename(columns={'Day': 'Date'})
        )
    elif level == 'monthly':
        out = (
            df_in.groupby(['City', 'MonthStart'], as_index=False)
            .agg(WindSpeed=('WindSpeed', 'mean'), WindDirection=('WindDirection', 'mean'))
            .rename(columns={'MonthStart': 'Date'})
        )
    else:
        out = df_in[['Date', 'City', 'WindSpeed', 'WindDirection']].copy()
    return out


def _effective_level(span_days: float, user_level: str) -> str:
    """Auto-coarsen aggregation for long spans so the time series never becomes an
    unreadable solid block. The user's choice is treated as the *finest* allowed
    granularity; we take the coarser of (user choice, span-based auto)."""
    order = {'hourly': 0, 'daily': 1, 'monthly': 2}
    if span_days <= 62:
        auto = 'hourly'
    elif span_days <= 1100:  # ~3 years
        auto = 'daily'
    else:
        auto = 'monthly'
    return max([user_level, auto], key=lambda lvl: order.get(lvl, 0))


# --- Wind-energy / turbine model (reference 3 MW turbine at 100 m hub height) ---
TURBINE_RATED_MW = 3.0
CUT_IN_MS = 3.0
RATED_MS = 12.0
CUT_OUT_MS = 25.0
HUB_HEIGHT_M = 100.0
MEAS_HEIGHT_M = 10.0
SHEAR_ALPHA = 1.0 / 7.0
AIR_DENSITY = 1.225  # kg/m3


def hub_height_speed(v10):
    """Extrapolate a 10 m wind speed to 100 m hub height (power-law wind profile)."""
    return v10 * (HUB_HEIGHT_M / MEAS_HEIGHT_M) ** SHEAR_ALPHA


def power_fraction(v_hub):
    """Fraction of rated power [0..1] from a standard turbine power curve:
    0 below cut-in (3 m/s), cubic ramp to rated (12 m/s), flat 1.0 to cut-out
    (25 m/s), then 0 (turbine shuts down in storms)."""
    v = np.atleast_1d(np.asarray(v_hub, dtype=float))
    frac = np.zeros_like(v)
    ramp = (v ** 3 - CUT_IN_MS ** 3) / (RATED_MS ** 3 - CUT_IN_MS ** 3)
    in_ramp = (v >= CUT_IN_MS) & (v < RATED_MS)
    frac[in_ramp] = np.clip(ramp[in_ramp], 0.0, 1.0)
    frac[(v >= RATED_MS) & (v < CUT_OUT_MS)] = 1.0
    return frac


def empty_fig(title: str):
    fig = px.scatter(title=title)
    fig.update_layout(template='wind_dark')
    return fig


def _build_nrel_fig():
    """Static validation chart: real NREL turbine output (2006, 4 US sites, 100 m,
    10-min) vs our synthetic power curve — both as fraction of rated capacity."""
    d = DATA_DIR / 'nrel'
    frames = []
    for i in (1, 2, 3, 4):
        p = d / f'{i}.csv'
        if p.exists():
            try:
                t = pd.read_csv(p)
                t.columns = [c.strip() for c in t.columns]
                frames.append(t[['100m wind speed (m/s)',
                                 'SCORE-lite power output at 100m (MW)',
                                 'rated power output at 100m (MW)']])
            except Exception:
                continue
    if not frames:
        return empty_fig('NREL reference data not available')

    nrel = pd.concat(frames, ignore_index=True)
    nrel.columns = ['wind', 'score', 'rated']
    cap = float(nrel['rated'].max()) or 30.0
    nrel['frac'] = (nrel['score'] / cap).clip(0, 1)
    nrel['bin'] = (nrel['wind'] // 0.5) * 0.5
    real = nrel.groupby('bin', as_index=False)['frac'].mean()
    real = real[real['bin'] <= 30]

    xv = np.linspace(0, 30, 240)
    model = power_fraction(xv)

    fig = go.Figure()
    fig.add_scatter(x=real['bin'], y=real['frac'], mode='markers',
                    name='NREL real output (2006, 4 sites)',
                    marker=dict(size=6, color='#f59e0b', opacity=0.85))
    fig.add_scatter(x=xv, y=model, mode='lines', name='our model power curve',
                    line=dict(color='#38bdf8', width=2.5))
    fig.update_layout(
        template='wind_dark',
        title='Model validation — real NREL turbine output vs our power curve',
        xaxis_title='Wind speed at 100 m (m/s)', yaxis_title='Power (fraction of rated)',
        legend=dict(x=0.02, y=0.98, bgcolor='rgba(0,0,0,0)'),
    )
    return fig


NREL_FIG = _build_nrel_fig()


app = Dash(__name__)
app.title = 'Wind Turbine Analytics – Germany (DWD Offline)'

# Inline SVG turbine icon for the brand mark, embedded as a data URI (reliable in Dash).
_TURBINE_SVG = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
    "stroke='%2304121a' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>"
    "<path d='M12 13v8'/><path d='M9 21h6'/>"
    "<path d='M12 12.5 12 4'/><path d='M12.6 12.1 19.2 8'/><path d='M11.4 12.9 4.8 16'/>"
    "<circle cx='12' cy='12.5' r='1.3' fill='%2304121a' stroke='none'/></svg>"
)
_TURBINE_DATA_URI = "data:image/svg+xml;utf8," + _TURBINE_SVG

app.layout = html.Div(className='app-shell', children=[

    # ---- Top bar ----
    html.Header(className='topbar', children=[
        html.Div(className='brand', children=[
            html.Span(className='brand-mark', children=[
                html.Img(src=_TURBINE_DATA_URI, alt='Wind turbine', width=24, height=24)
            ]),
            html.Span(className='brand-text', children=[
                html.Span('Wind Analytics', className='brand-name'),
                html.Span('DWD · Germany', className='brand-sub'),
            ]),
        ]),
        html.Span(className='live-pill', children=[
            html.Span(className='live-dot'),
            'Offline dataset · live filters',
        ]),
    ]),

    html.Div(className='container', children=[

        # ---- Hero (Higgsfield-generated cinematic banner, animated via CSS Ken Burns) ----
        html.Section(className='hero', children=[
            html.Img(src='/assets/hero-wind.webp', className='hero-bg', alt='', **{'aria-hidden': 'true'}),
            html.Span(className='hero-overlay', **{'aria-hidden': 'true'}),
            html.P('DWD Offline · Germany', className='eyebrow'),
            html.H1('Wind Turbine Time Series Analytics – Germany'),
            html.P(
                'Same dashboard idea for wind-turbine analysis, now fully offline with official German DWD hourly wind data. '
                'Select one or multiple German cities to compare turbine-relevant wind conditions.',
                className='subtitle',
            ),
        ]),

        # ---- Toolbar / filters ----
        html.Div(className='toolbar', children=[
            html.Div(className='field', style={'flex': 1.2, 'minWidth': '280px'}, children=[
                html.Label('German cities'),
                dcc.Dropdown(
                    id='city_filter',
                    options=[{'label': city, 'value': city} for city in STATIONS],
                    value=DEFAULT_CITIES,
                    clearable=False,
                    multi=True,
                ),
            ]),
            html.Div(className='field', style={'flex': 1, 'minWidth': '260px'}, children=[
                html.Label('Date range'),
                dcc.DatePickerRange(id='date_filter', display_format='YYYY-MM-DD'),
            ]),
            html.Div(className='field', style={'flex': 0.8, 'minWidth': '220px'}, children=[
                html.Label('Aggregation'),
                dcc.Dropdown(
                    id='agg_level',
                    options=[
                        {'label': 'Raw hourly data', 'value': 'hourly'},
                        {'label': 'Daily', 'value': 'daily'},
                        {'label': 'Monthly', 'value': 'monthly'},
                    ],
                    value='hourly',
                    clearable=False,
                ),
            ]),
        ]),

        dcc.Loading(
            id='loading', type='default', color='#38bdf8',
            children=[
                html.Div(id='status_text', className='status'),

                html.Div(id='kpi_cards', className='kpi-grid'),

                # ---- Charts ----
                html.Div(className='charts', children=[
                    html.Div(className='chart-card wide', children=dcc.Graph(
                        id='wind_map', animate=True,
                        animation_options={'frame': {'redraw': True},
                                           'transition': {'duration': 650, 'easing': 'cubic-in-out'}},
                    )),
                    html.Div(className='chart-card', children=dcc.Graph(id='power_curve')),
                    html.Div(className='chart-card', children=dcc.Graph(id='capacity_rank')),
                    html.Div(className='chart-card wide', children=dcc.Graph(
                        id='nrel_curve', figure=NREL_FIG)),
                    html.Div(className='chart-card wide', children=dcc.Graph(id='time_series')),
                    html.Div(className='chart-card', children=dcc.Graph(id='speed_hist')),
                    html.Div(className='chart-card', children=dcc.Graph(id='wind_rose')),
                    html.Div(className='chart-card', children=dcc.Graph(id='scatter')),
                    html.Div(className='chart-card', children=dcc.Graph(id='change_ts')),
                    html.Div(className='chart-card wide', children=dcc.Graph(id='heatmap')),
                    html.Div(className='chart-card wide', children=dcc.Graph(id='monthly_box')),
                    html.Div(className='chart-card wide', children=dcc.Graph(id='monthly_bar')),
                ]),
            ],
        ),

        html.Footer('Wind Turbine Analytics · Deutscher Wetterdienst (DWD) hourly wind data · offline build',
                    className='app-footer'),
    ]),
])


@app.callback(
    Output('date_filter', 'start_date'),
    Output('date_filter', 'end_date'),
    Input('city_filter', 'value')
)
def update_date_bounds(cities):
    if not cities:
        return None, None
    if isinstance(cities, str):
        cities = [cities]
    mins, maxs = [], []
    for city in cities:
        try:
            df = load_city_data(city)
            mins.append(df['Date'].min())
            maxs.append(df['Date'].max())
        except Exception:
            continue
    if not mins:
        return None, None
    return min(mins).date(), max(maxs).date()


@app.callback(
    [Output('status_text', 'children'),
     Output('kpi_cards', 'children'),
     Output('time_series', 'figure'),
     Output('heatmap', 'figure'),
     Output('speed_hist', 'figure'),
     Output('wind_rose', 'figure'),
     Output('scatter', 'figure'),
     Output('change_ts', 'figure'),
     Output('monthly_box', 'figure'),
     Output('monthly_bar', 'figure'),
     Output('wind_map', 'figure'),
     Output('power_curve', 'figure'),
     Output('capacity_rank', 'figure')],
    [Input('city_filter', 'value'),
     Input('date_filter', 'start_date'),
     Input('date_filter', 'end_date'),
     Input('agg_level', 'value')]
)
def update_dashboard(cities, start_date: str | None, end_date: str | None, agg_level: str):
    if not cities:
        empty = empty_fig('No city selected')
        return 'Please select at least one city.', [], empty, empty, empty, empty, empty, empty, empty, empty, empty, empty, empty
    if isinstance(cities, str):
        cities = [cities]

    try:
        df = load_multiple_cities(cities)
    except Exception as exc:
        empty = empty_fig('Data could not be loaded')
        return f'Error while loading data: {exc}', [], empty, empty, empty, empty, empty, empty, empty, empty, empty, empty, empty

    if start_date:
        df = df[df['Date'] >= pd.to_datetime(start_date)]
    if end_date:
        df = df[df['Date'] <= pd.to_datetime(end_date) + pd.Timedelta(days=1) - pd.Timedelta(hours=1)]

    if df.empty:
        empty = empty_fig('No data for selected filters')
        return 'No data found for this selection.', [], empty, empty, empty, empty, empty, empty, empty, empty, empty, empty, empty

    span_days = (df['Date'].max() - df['Date'].min()).days
    eff_level = _effective_level(span_days, agg_level)
    agg = aggregate_data(df, eff_level)
    # KPIs are computed on MEASURED observations only, so the professor's real
    # statistics are never altered by gap-filling.
    stats_src = df[~df['Imputed']] if 'Imputed' in df.columns else df
    if stats_src.empty:
        stats_src = df
    city_stats = (
        stats_src.groupby('City', as_index=False)
        .agg(
            AvgWind=('WindSpeed', 'mean'),
            MaxWind=('WindSpeed', 'max'),
            CalmHours=('CalmFlag', 'sum'),
            StrongHours=('StrongWindFlag', 'sum'),
            StationId=('StationId', 'first')
        )
        .sort_values('City')
    )

    # --- Wind-energy metrics per city (measured data, extrapolated to hub height) ---
    meas = stats_src.dropna(subset=['WindSpeed']).copy()
    meas['v100'] = hub_height_speed(meas['WindSpeed'])
    meas['pfrac'] = power_fraction(meas['v100'])
    energy = (
        meas.groupby('City', as_index=False)
        .agg(CF=('pfrac', 'mean'), Vhub=('v100', 'mean'),
             V3=('v100', lambda s: float((s ** 3).mean())))
    )
    energy['CF_pct'] = energy['CF'] * 100.0
    energy['AnnualGWh'] = energy['CF'] * TURBINE_RATED_MW * 8760.0 / 1000.0
    energy['PowerDensity'] = 0.5 * AIR_DENSITY * energy['V3']
    city_stats = city_stats.merge(
        energy[['City', 'CF_pct', 'AnnualGWh', 'PowerDensity']], on='City', how='left')

    kpis = []
    for _, row in city_stats.iterrows():
        card = [
            html.H3(row['City']),
            html.P(f"Station {int(row['StationId']):05d}", className='kpi-station'),
            html.P(f"Avg: {row['AvgWind']:.2f} m/s", className='kpi-avg'),
            html.P(f"Max: {row['MaxWind']:.2f} m/s"),
            html.P(f"Calm <1 m/s: {int(row['CalmHours']):,}"),
            html.P(f"Strong ≥10 m/s: {int(row['StrongHours']):,}"),
        ]
        if pd.notna(row.get('CF_pct')):
            card += [
                html.P(f"Capacity factor: {row['CF_pct']:.1f}%", className='kpi-energy'),
                html.P(f"Annual energy: {row['AnnualGWh']:.1f} GWh"),
                html.P(f"Power density: {row['PowerDensity']:.0f} W/m²"),
            ]
        kpis.append(html.Div(className='kpi-card', children=card))

    total_rows = len(df)
    imputed_rows = int(df['Imputed'].sum()) if 'Imputed' in df.columns else 0
    measured_rows = total_rows - imputed_rows
    imputed_pct = (100 * imputed_rows / total_rows) if total_rows else 0
    status_text = (
        f"Cities: {', '.join(cities)} · "
        f"Period: {df['Date'].min():%Y-%m-%d} to {df['Date'].max():%Y-%m-%d} · "
        f"Measured: {measured_rows:,} · Filled: {imputed_rows:,} ({imputed_pct:.1f}%) · "
        f"Total: {total_rows:,}"
    )

    fig_time = px.line(
        agg, x='Date', y='WindSpeed', color='City', render_mode='webgl',
        title=f'Wind speed over time by city — {eff_level} mean'
    )
    fig_time.update_layout(template='wind_dark', yaxis_title='m/s', legend_title='City')

    # Mark aggregated periods that are mostly RECONSTRUCTED (>=50% imputed), so the
    # viewer can tell filled stretches from measured ones (one shared legend entry).
    if eff_level == 'daily':
        frac = df.groupby(['City', 'Day'], as_index=False)['Imputed'].mean().rename(
            columns={'Day': 'Date', 'Imputed': 'frac'})
    elif eff_level == 'monthly':
        frac = df.groupby(['City', 'MonthStart'], as_index=False)['Imputed'].mean().rename(
            columns={'MonthStart': 'Date', 'Imputed': 'frac'})
    else:
        frac = df[['City', 'Date', 'Imputed']].rename(columns={'Imputed': 'frac'})
    overlay = agg.merge(frac, on=['City', 'Date'], how='left')
    overlay = overlay[overlay['frac'] >= 0.5]
    if not overlay.empty:
        fig_time.add_scatter(
            x=overlay['Date'], y=overlay['WindSpeed'], mode='markers',
            name='≥50% reconstructed', legendgroup='reconstructed',
            marker=dict(symbol='circle-open', size=5, color='rgba(205,215,235,0.65)',
                        line=dict(width=1, color='rgba(205,215,235,0.65)')),
            hovertemplate='reconstructed period<extra></extra>',
        )

    heat_df = (
        df.groupby(['City', 'Hour', 'MonthNumber'], as_index=False)['WindSpeed']
        .mean()
    )
    fig_heat = px.density_heatmap(
        heat_df,
        x='MonthNumber',
        y='Hour',
        z='WindSpeed',
        facet_col='City',
        facet_col_wrap=3,
        histfunc='avg',
        labels={'MonthNumber': 'Month', 'Hour': 'Hour of day', 'WindSpeed': 'Mean m/s'},
        title='Heatmap of average wind speed by hour and month'
    )
    fig_heat.update_layout(template='wind_dark')

    fig_hist = px.histogram(
        df, x='WindSpeed', color='City', nbins=50, barmode='overlay', opacity=0.5,
        histnorm='probability density',
        title='Distribution of hourly wind speed (normalised for fair comparison)'
    )
    fig_hist.update_layout(template='wind_dark', xaxis_title='m/s',
                           yaxis_title='density', legend_title='City')
    # Overlay a fitted Weibull distribution per city (Justus empirical method, no scipy).
    hist_colors = {tr.name: tr.marker.color for tr in fig_hist.data if tr.name}
    for city in [c for c in cities if c in set(df['City'])]:
        s = df.loc[df['City'] == city, 'WindSpeed'].dropna()
        mu, sd = float(s.mean()), float(s.std())
        if mu > 0 and sd > 0 and len(s) > 10:
            k = (sd / mu) ** (-1.086)          # shape
            c = mu / math.gamma(1.0 + 1.0 / k)  # scale
            xv = np.linspace(0.05, float(s.max()), 220)
            pdf = (k / c) * (xv / c) ** (k - 1.0) * np.exp(-(xv / c) ** k)
            fig_hist.add_scatter(
                x=xv, y=pdf, mode='lines', name=f'{city} · Weibull (k={k:.2f}, c={c:.1f})',
                line=dict(color=hist_colors.get(city, '#eaf1fb'), width=2.4),
            )

    rose_df = df.dropna(subset=['WindDirection']).copy()
    rose_df['DirBin'] = ((rose_df['WindDirection'] // 30) * 30).astype(int) % 360
    rose = rose_df.groupby(['City', 'DirBin'], as_index=False).size()
    rose['Frequency'] = rose.groupby('City')['size'].transform(lambda s: 100 * s / s.sum())
    fig_rose = px.bar_polar(
        rose, r='Frequency', theta='DirBin', color='City',
        title='Wind rose — how often the wind blows from each direction (%)'
    )
    fig_rose.update_traces(opacity=0.7)
    fig_rose.update_layout(
        template='wind_dark', legend_title='City',
        polar=dict(angularaxis=dict(rotation=90, direction='clockwise')),
    )

    dens_df = df.dropna(subset=['WindDirection', 'WindSpeed']).copy()
    fig_scatter = px.density_heatmap(
        dens_df, x='WindDirection', y='WindSpeed',
        facet_col='City', facet_col_wrap=3, nbinsx=24, nbinsy=30,
        labels={'WindDirection': 'Direction (°)', 'WindSpeed': 'm/s'},
        title='Density — wind direction vs wind speed'
    )
    fig_scatter.update_layout(template='wind_dark')

    change_df = df.dropna(subset=['WindSpeedChange']).copy()
    if eff_level == 'hourly':
        change_agg = change_df[['Date', 'City', 'WindSpeedChange']].copy()
    elif eff_level == 'daily':
        change_agg = (
            change_df.groupby(['City', 'Day'], as_index=False)
            .agg(WindSpeedChange=('WindSpeedChange', 'mean'))
            .rename(columns={'Day': 'Date'})
        )
    else:
        change_agg = (
            change_df.groupby(['City', 'MonthStart'], as_index=False)
            .agg(WindSpeedChange=('WindSpeedChange', 'mean'))
            .rename(columns={'MonthStart': 'Date'})
        )

    fig_change = px.line(
        change_agg, x='Date', y='WindSpeedChange', color='City', render_mode='webgl',
        title=f'Wind-speed variability — mean change per {eff_level} step'
    )
    fig_change.update_layout(template='wind_dark', yaxis_title='Δ m/s', legend_title='City')

    # Seasonality: distribution of wind speed by month of year (Jan -> Dec)
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    box_df = df.copy()
    box_df['MonthName'] = box_df['MonthNumber'].map(lambda m: month_names[int(m) - 1])
    fig_box = px.box(
        box_df, x='MonthName', y='WindSpeed', color='City', points=False,
        category_orders={'MonthName': month_names},
        title='Seasonality — wind speed by month of year'
    )
    fig_box.update_layout(template='wind_dark', xaxis_title='Month of year', yaxis_title='m/s')

    # Long-term trend: annual mean wind speed by year
    year_df = df.copy()
    year_df['Year'] = year_df['Date'].dt.year
    year_mean = (
        year_df.groupby(['City', 'Year'], as_index=False)['WindSpeed']
        .mean()
        .rename(columns={'WindSpeed': 'MeanWindSpeed'})
    )
    fig_month_bar = px.line(
        year_mean, x='Year', y='MeanWindSpeed', color='City', markers=True,
        title='Long-term trend — annual mean wind speed'
    )
    fig_month_bar.update_layout(template='wind_dark', xaxis_title='Year', yaxis_title='m/s')

    # ---- Turbine power curve (3 MW ref) with each city's mean operating point ----
    curve_v = np.linspace(0, 27, 240)
    curve_p = power_fraction(curve_v) * TURBINE_RATED_MW
    fig_power = px.area(
        x=curve_v, y=curve_p,
        title='Turbine power curve (3 MW reference · 100 m hub)'
    )
    fig_power.update_traces(line_color='#38bdf8', fillcolor='rgba(56,189,248,0.12)')
    for xv, lbl in [(CUT_IN_MS, 'cut-in'), (RATED_MS, 'rated'), (CUT_OUT_MS, 'cut-out')]:
        fig_power.add_vline(x=xv, line=dict(color='rgba(255,255,255,0.22)', dash='dot'),
                            annotation_text=lbl, annotation_position='top',
                            annotation_font_color='#8394b0')
    if not energy.empty:
        ev = energy['Vhub'].to_numpy()
        ep = power_fraction(ev) * TURBINE_RATED_MW
        fig_power.add_scatter(
            x=ev, y=ep, mode='markers+text', text=energy['City'], textposition='top center',
            marker=dict(size=11, color='#f59e0b', line=dict(color='#fff', width=1)),
            textfont=dict(color='#eaf1fb', size=10), name='city mean', showlegend=False,
            hovertemplate='%{text}: hub %{x:.1f} m/s → %{y:.2f} MW<extra></extra>',
        )
    fig_power.update_layout(template='wind_dark', xaxis_title='Wind speed at hub (m/s)',
                            yaxis_title='Power (MW)', showlegend=False)

    # ---- Wind-energy potential: capacity factor ranking by city ----
    rank = energy.sort_values('CF_pct')
    fig_rank = px.bar(
        rank, x='CF_pct', y='City', orientation='h', color='CF_pct',
        color_continuous_scale=WIND_SEQUENTIAL,
        title='Wind-energy potential — capacity factor by city'
    )
    fig_rank.update_layout(template='wind_dark', xaxis_title='Capacity factor (%)',
                           yaxis_title='', coloraxis_showscale=False)

    # ---- Interactive map: highlight the SHAPE (Bundesland) of each selected city ----
    map_stats = city_stats.copy()
    map_stats['State'] = map_stats['StationId'].map(lambda s: STATION_STATE.get(int(s)))
    map_stats['lat'] = map_stats['StationId'].map(lambda s: STATION_COORDS.get(int(s), (None, None))[0])
    map_stats['lon'] = map_stats['StationId'].map(lambda s: STATION_COORDS.get(int(s), (None, None))[1])
    state_wind = (
        map_stats.dropna(subset=['State'])
        .groupby('State', as_index=False)['AvgWind'].mean()
    )

    fig_map = go.Figure()
    if GERMANY_STATES is not None:
        all_states = [f['properties']['name'] for f in GERMANY_STATES['features']]
        # base layer: faint full Germany so the country shape is always visible
        fig_map.add_choropleth(
            geojson=GERMANY_STATES, locations=all_states, featureidkey='properties.name',
            z=[0] * len(all_states), showscale=False,
            colorscale=[[0, 'rgba(28, 42, 72, 0.55)'], [1, 'rgba(28, 42, 72, 0.55)']],
            marker=dict(line=dict(color='rgba(255,255,255,0.16)', width=0.6)),
            hoverinfo='skip',
        )
        # highlight layer: the selected cities' states, coloured by avg wind
        if not state_wind.empty:
            fig_map.add_choropleth(
                geojson=GERMANY_STATES, locations=state_wind['State'],
                featureidkey='properties.name', z=state_wind['AvgWind'],
                colorscale=WIND_SEQUENTIAL, showscale=True,
                marker=dict(line=dict(color='rgba(125,211,252,0.95)', width=1.6)),
                colorbar=dict(title='m/s'),
                hovertemplate='%{location}<br>avg %{z:.2f} m/s<extra></extra>',
            )

    pts = map_stats.dropna(subset=['lat', 'lon'])
    if not pts.empty:
        fig_map.add_scattergeo(
            lat=pts['lat'], lon=pts['lon'], mode='markers+text',
            text=pts['City'], textposition='top center',
            textfont=dict(color='#eaf1fb', size=11, family='Fira Sans'),
            marker=dict(size=9, color='#f59e0b', line=dict(color='#ffffff', width=1)),
            hovertext=[f'{c}: {w:.2f} m/s' for c, w in zip(pts['City'], pts['AvgWind'])],
            hoverinfo='text', showlegend=False,
        )

    # Animated zoom onto the selected states' shapes (transitions via animate=True).
    lat_rng, lon_rng = _state_bounds(list(state_wind['State']) if not state_wind.empty else [])
    fig_map.update_geos(
        resolution=50, scope='europe', showcountries=True,
        countrycolor='rgba(255,255,255,0.15)', showland=True, landcolor='#0a1220',
        showocean=True, oceancolor='#070b16', lakecolor='#070b16',
        bgcolor='rgba(0,0,0,0)', framecolor='rgba(255,255,255,0.10)',
        lataxis_range=lat_rng, lonaxis_range=lon_rng,
    )
    fig_map.update_layout(
        template='wind_dark', margin=dict(l=0, r=0, t=56, b=0),
        transition=dict(duration=650, easing='cubic-in-out'),
        title='Wind by region — the selected city’s shape is highlighted',
    )

    return (status_text, kpis, fig_time, fig_heat, fig_hist, fig_rose, fig_scatter,
            fig_change, fig_box, fig_month_bar, fig_map, fig_power, fig_rank)


if __name__ == '__main__':
    app.run(debug=True)
