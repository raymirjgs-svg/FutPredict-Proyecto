# FutPredict.py - Versión con debug y timeouts
"""FutPredict - Reflex app con progreso REAL y debug mejorado."""
import reflex as rx
import pandas as pd
import requests
from io import BytesIO
import os
import time
import logging
import asyncio
import numpy as np
from typing import Dict, Any, List, Tuple, Optional
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# ---------------------------
# Config con timeouts y debug
# ---------------------------
logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("futbol")

# URLs alternativas para datos de fútbol - ACTUALIZADO 2025-2026
DATA_URLS = [
    "https://www.football-data.co.uk/mmz4281/2526/all-euro-data-2025-2026.xlsx",  # ✨ Nueva temporada 2025-2026
    "https://www.football-data.co.uk/mmz4281/2425/all-euro-data-2024-2025.xlsx",  # fallback 2024-2025
    "https://www.football-data.co.uk/mmz4281/2324/all-euro-data-2023-2024.xlsx"   # fallback 2023-2024
]

DATA_CACHE_DIR = "data_cache"
os.makedirs(DATA_CACHE_DIR, exist_ok=True)

LEAGUES = {
    "E0": "England Premier",
    "E1": "England Championship", 
    "SP1": "Spain Primera Division",
    "I1": "Italy Serie A",
    "D1": "Germany Bundesliga 1",
    "F1": "France Ligue 1",
}

STATS_TO_PREDICT = {
    "Goles": ("FTHG", "FTAG"),
    "Tiros": ("HS", "AS"),
    "Tiros a Puerta": ("HST", "AST"),
    "Faltas": ("HF", "AF"),
    "Corners": ("HC", "AC"),
    "Tarjetas Amarillas": ("HY", "AY"),
    "Tarjetas Rojas": ("HR", "AR"),
}

# Datos de prueba (fallback)
SAMPLE_DATA = {
    "E0": pd.DataFrame({
        "HomeTeam": ["Arsenal", "Chelsea", "Liverpool", "Man City", "Arsenal"],
        "AwayTeam": ["Chelsea", "Liverpool", "Man City", "Arsenal", "Chelsea"],
        "FTHG": [2, 1, 3, 2, 1],
        "FTAG": [1, 2, 1, 1, 0],
        "HS": [15, 12, 18, 16, 13],
        "AS": [8, 14, 10, 12, 7],
        "HST": [6, 5, 8, 7, 5],
        "AST": [3, 6, 4, 5, 2],
        "HF": [12, 15, 8, 10, 14],
        "AF": [8, 10, 12, 14, 9],
        "HC": [8, 6, 10, 7, 5],
        "AC": [4, 8, 5, 6, 3],
        "HY": [2, 3, 1, 2, 4],
        "AY": [1, 2, 3, 1, 2],
        "HR": [0, 0, 1, 0, 0],
        "AR": [0, 1, 0, 0, 0],
    })
}


class State(rx.State):
    # UI / progreso
    loading: bool = False
    progreso: int = 0
    mensaje: str = "Presiona para descargar datos ⚽"
    datos_cargados: bool = False
    debug_info: str = ""

    # Datos y modelos
    dfs: Dict[str, Any] = {}
    modelos: Dict[str, Dict[str, Any]] = {}
    precisiones: Dict[str, Dict[str, float]] = {}

    # Selectores UI
    ligas_disponibles: List[str] = []
    liga_seleccionada: str = ""
    equipos_disponibles: List[str] = []
    equipo_local: str = ""
    equipo_visitante: str = ""

    # Prediccion
    predicciones: Dict[str, Dict[str, Any]] = {}
    lista_predicciones: List[str] = []

    # Estadísticas
    num_ligas: int = 0
    num_partidos: int = 0
    num_modelos: int = 0

    # DEBUG: usar datos de ejemplo
    usar_datos_ejemplo: bool = False

    async def usar_ejemplo(self):
        """Cargar datos de ejemplo para pruebas rápidas."""
        self.loading = True
        self.progreso = 0
        self.mensaje = "🧪 Cargando datos de ejemplo..."
        self.debug_info = "Iniciando con datos de muestra"
        
        try:
            # Simular carga
            for i in range(0, 101, 20):
                self.progreso = i
                self.mensaje = f"🧪 Procesando datos de ejemplo... {i}%"
                yield
                await asyncio.sleep(0.1)
            
            # Usar datos de muestra
            self.dfs = SAMPLE_DATA
            self.num_ligas = len(self.dfs)
            self.num_partidos = sum(len(df) for df in self.dfs.values())
            
            # Entrenar modelos simples
            self.modelos = {}
            self.precisiones = {}
            
            for lc, df in self.dfs.items():
                self.modelos[lc] = {}
                self.precisiones[lc] = {}
                
                for stat, (col_l, col_v) in STATS_TO_PREDICT.items():
                    if col_l in df.columns and col_v in df.columns:
                        # Modelo simple de ejemplo
                        model = RandomForestRegressor(n_estimators=10, random_state=42)
                        X = df[[col_l, col_v]].values
                        y = (df[col_l] + df[col_v]).values
                        model.fit(X, y)
                        
                        self.modelos[lc][stat] = model
                        self.precisiones[lc][stat] = 85.0  # Precisión ficticia
            
            self.num_modelos = sum(len(m) for m in self.modelos.values())
            
            # Configurar UI
            self.ligas_disponibles = [LEAGUES[lc] for lc in self.dfs.keys()]
            self.datos_cargados = True
            if self.ligas_disponibles:
                self.liga_seleccionada = self.ligas_disponibles[0]
                self.actualizar_equipos()
            
            self.mensaje = "✅ Datos de ejemplo cargados"
            self.debug_info = f"Ligas: {self.num_ligas}, Partidos: {self.num_partidos}, Modelos: {self.num_modelos}"
            
        except Exception as e:
            self.mensaje = f"❌ Error: {e}"
            self.debug_info = f"Error en datos ejemplo: {e}"
            logger.error(f"Error en ejemplo: {e}")
        finally:
            self.loading = False

    async def iniciar_compuesto(self):
        """Flujo compuesto con timeouts y mejor manejo de errores."""
        if self.loading:
            return
        
        self.loading = True
        self.datos_cargados = False
        self.progreso = 0
        self.mensaje = "🔄 Iniciando proceso..."
        self.debug_info = "Proceso iniciado"
        
        try:
            # === Descarga con timeout ===
            self.mensaje = "📡 Descargando datos (timeout 60s)..."
            self.debug_info = "Intentando descarga..."
            yield
            
            # Usar timeout para evitar colgarse
            try:
                dfs = await asyncio.wait_for(
                    asyncio.to_thread(self._download_excel_threadsafe), 
                    timeout=60.0
                )
            except asyncio.TimeoutError:
                self.debug_info = "Timeout en descarga, usando datos de ejemplo"
                logger.warning("Timeout en descarga, usando datos de ejemplo")
                dfs = SAMPLE_DATA.copy()
            
            if not dfs:
                self.debug_info = "Sin datos, usando ejemplo"
                dfs = SAMPLE_DATA.copy()
            
            self.dfs = dfs
            self.num_ligas = len(self.dfs)
            self.num_partidos = sum(len(df) for df in self.dfs.values() if isinstance(df, pd.DataFrame))
            
            self.progreso = 30
            self.debug_info = f"Datos cargados: {self.num_ligas} ligas, {self.num_partidos} partidos"
            yield
            
            # === Preparar trabajos de entrenamiento ===
            jobs: List[Tuple[str, str]] = []
            for lc, df in self.dfs.items():
                if lc not in LEAGUES or not isinstance(df, pd.DataFrame):
                    continue
                for stat, (col_l, col_v) in STATS_TO_PREDICT.items():
                    if col_l in df.columns and col_v in df.columns:
                        if df[[col_l, col_v]].dropna().shape[0] >= 5:  # Menos restrictivo
                            jobs.append((lc, stat))
            
            total_jobs = max(1, len(jobs))
            self.debug_info = f"Entrenar {len(jobs)} modelos"
            logger.info(f"Total modelos a entrenar: {len(jobs)}")

            # === Entrenamiento con timeouts ===
            self.mensaje = "🤖 Entrenando modelos..."
            trained = 0
            self.modelos = {}
            self.precisiones = {}

            for i, (lc, stat) in enumerate(jobs):
                try:
                    # Timeout por modelo para evitar colgarse
                    trained_model, accuracy = await asyncio.wait_for(
                        asyncio.to_thread(self._train_one_model, lc, stat),
                        timeout=10.0
                    )
                    
                    if trained_model is not None:
                        if lc not in self.modelos:
                            self.modelos[lc] = {}
                        if lc not in self.precisiones:
                            self.precisiones[lc] = {}
                        
                        self.modelos[lc][stat] = trained_model
                        self.precisiones[lc][stat] = accuracy
                        logger.info(f"✓ Entrenado {stat} en {lc} (acc {accuracy:.1f}%)")
                    
                except asyncio.TimeoutError:
                    logger.warning(f"Timeout entrenando {stat} en {lc}")
                except Exception as e:
                    logger.error(f"Error training {stat} in {lc}: {e}")
                
                trained += 1
                pct = 30 + int((trained / total_jobs) * 65)
                self.progreso = min(95, pct)
                self.debug_info = f"Entrenado {trained}/{total_jobs} modelos"
                yield

            # === Finalizar ===
            self.num_modelos = sum(len(m) for m in self.modelos.values())
            self.progreso = 100
            self.mensaje = "✅ Listo: selecciona liga y equipos"
            self.debug_info = f"Completado: {self.num_modelos} modelos entrenados"
            
            self.ligas_disponibles = [LEAGUES[lc] for lc in self.dfs.keys() if lc in LEAGUES]
            self.datos_cargados = True
            if self.ligas_disponibles:
                self.liga_seleccionada = self.ligas_disponibles[0]
                self.actualizar_equipos()
                
        except Exception as e:
            logger.exception("Error en flujo compuesto: %s", e)
            self.mensaje = f"❌ Error: {e}"
            self.debug_info = f"Error general: {e}"
        finally:
            self.loading = False

    def _download_excel_threadsafe(self) -> Dict[str, pd.DataFrame]:
        """Descarga con múltiples URLs de respaldo."""
        cache_file = os.path.join(DATA_CACHE_DIR, "fut_data.xlsx")
        
        # Verificar caché
        try:
            if os.path.exists(cache_file):
                age = time.time() - os.path.getmtime(cache_file)
                if age < 7200:  # 2 horas
                    logger.info("Usando datos desde caché...")
                    return pd.read_excel(cache_file, sheet_name=None)
        except Exception as e:
            logger.warning(f"Error leyendo caché: {e}")

        # Intentar descargar de URLs
        for i, url in enumerate(DATA_URLS):
            try:
                logger.info(f"Intentando descargar desde URL {i+1}/{len(DATA_URLS)}")
                resp = requests.get(url, timeout=30)
                resp.raise_for_status()
                
                # Guardar caché
                with open(cache_file, "wb") as f:
                    f.write(resp.content)
                
                # Leer y retornar
                return pd.read_excel(BytesIO(resp.content), sheet_name=None)
                
            except Exception as e:
                logger.error(f"Error con URL {url}: {e}")
                continue
        
        # Fallback al caché si existe
        try:
            if os.path.exists(cache_file):
                logger.info("Usando caché como último recurso...")
                return pd.read_excel(cache_file, sheet_name=None)
        except Exception:
            pass
            
        logger.error("No se pudieron cargar datos reales")
        return {}

    def _train_one_model(self, league_code: str, stat: str) -> Tuple[Optional[Any], float]:
        """Entrenamiento optimizado con menos datos."""
        try:
            df = self.dfs.get(league_code)
            if df is None or not isinstance(df, pd.DataFrame):
                return None, 0.0
                
            col_l, col_v = STATS_TO_PREDICT[stat]
            if col_l not in df.columns or col_v not in df.columns:
                return None, 0.0
                
            X_df = df[[col_l, col_v]].dropna()
            if len(X_df) < 5:  # Menos restrictivo
                return None, 0.0
                
            y = (X_df[col_l] + X_df[col_v]).values
            X = X_df.values
            
            # Modelo más simple para evitar timeouts
            model = RandomForestRegressor(
                n_estimators=20,  # Menos árboles
                max_depth=8,
                random_state=42, 
                n_jobs=1
            )
            
            if len(X) > 10:
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.3, random_state=42
                )
                model.fit(X_train, y_train)
                pred = model.predict(X_test)
                mae = mean_absolute_error(y_test, pred)
                mean_y = np.mean(y_test) if len(y_test) > 0 else 1.0
                accuracy = max(0.0, min(100.0, (1 - mae / mean_y) * 100)) if mean_y > 0 else 50.0
            else:
                # Pocos datos, solo fit sin validación
                model.fit(X, y)
                accuracy = 75.0  # Estimación
            
            return model, accuracy
            
        except Exception as e:
            logger.error(f"Error en _train_one_model para {league_code}-{stat}: {e}")
            return None, 0.0

    def actualizar_equipos(self):
        """Actualizar lista de equipos disponibles."""
        if not self.liga_seleccionada:
            self.equipos_disponibles = []
            return
            
        codigo = next((c for c, n in LEAGUES.items() if n == self.liga_seleccionada), None)
        if not codigo or codigo not in self.dfs:
            self.equipos_disponibles = []
            return
            
        df = self.dfs[codigo]
        if not isinstance(df, pd.DataFrame):
            self.equipos_disponibles = []
            return
            
        equipos = set()
        if 'HomeTeam' in df.columns:
            equipos.update(df['HomeTeam'].dropna().unique())
        if 'AwayTeam' in df.columns:
            equipos.update(df['AwayTeam'].dropna().unique())
            
        self.equipos_disponibles = sorted(equipos)

    async def predecir_partido(self):
        """Generar predicciones."""
        if not self.equipo_local or not self.equipo_visitante:
            self.mensaje = "❌ Selecciona ambos equipos"
            return
            
        if self.equipo_local == self.equipo_visitante:
            self.mensaje = "❌ Los equipos deben ser diferentes"
            return
            
        self.predicciones = {}
        self.lista_predicciones = []
        
        codigo = next((c for c, n in LEAGUES.items() if n == self.liga_seleccionada), None)
        if not codigo or codigo not in self.dfs or codigo not in self.modelos:
            self.mensaje = "❌ No hay datos/modelos para la liga seleccionada."
            return
            
        df = self.dfs[codigo]
        
        # Calcular estadísticas promedio
        stats_local = {}
        stats_visit = {}
        
        for stat, (col_l, col_v) in STATS_TO_PREDICT.items():
            if col_l in df.columns and col_v in df.columns:
                avg_local = df[df['HomeTeam'] == self.equipo_local][col_l].mean()
                avg_visit = df[df['AwayTeam'] == self.equipo_visitante][col_v].mean()
                stats_local[stat] = float(avg_local) if not pd.isna(avg_local) else 1.0
                stats_visit[stat] = float(avg_visit) if not pd.isna(avg_visit) else 1.0
        
        # Predecir
        for stat, model in self.modelos[codigo].items():
            try:
                feat = [stats_local.get(stat, 1.0), stats_visit.get(stat, 1.0)]
                pred = model.predict([feat])[0]
                prec = self.precisiones.get(codigo, {}).get(stat, 0.0)
                
                self.predicciones[stat] = {
                    "prediccion": round(float(pred), 1),
                    "precision": round(float(prec), 1),
                    "local": round(feat[0], 1),
                    "visitante": round(feat[1], 1),
                }
                self.lista_predicciones.append(stat)
            except Exception as e:
                logger.error(f"Error prediciendo {stat}: {e}")
                
        if self.lista_predicciones:
            self.mensaje = "✅ Predicciones generadas."
        else:
            self.mensaje = "⚠️ No se pudieron generar predicciones."

    # Setters UI
    def set_liga(self, value: str):
        self.liga_seleccionada = value
        self.actualizar_equipos()
        self.predicciones = {}
        self.lista_predicciones = []

    def set_local(self, value: str):
        self.equipo_local = value
        self.predicciones = {}
        self.lista_predicciones = []

    def set_visitante(self, value: str):
        self.equipo_visitante = value
        self.predicciones = {}
        self.lista_predicciones = []


# ---------------------------
# UI Components
# ---------------------------
def spinner_futbol() -> rx.Component:
    return rx.text(
        "⚽", 
        font_size="4em", 
        margin="1em",
        style={"animation": "spin 2s linear infinite"}
    )

def pantalla_carga() -> rx.Component:
    return rx.center(
        rx.vstack(
            spinner_futbol(),
            rx.text(State.mensaje, size="5", color_scheme="blue", weight="bold"),
            rx.progress(value=State.progreso, width="320px", color_scheme="green"),
            rx.text(f"{State.progreso}%", size="4", color_scheme="gray"),
            rx.text(State.debug_info, size="2", color_scheme="gray", style={"font_family": "monospace"}),
            rx.text("Proceso con timeouts para evitar colgarse", size="2", color_scheme="orange"),
            spacing="4", 
            align="center"
        ),
        height="90vh"
    )

def selector_liga() -> rx.Component:
    return rx.vstack(
        rx.heading("⚽ Seleccionar Liga", size="5"),
        rx.select(
            State.ligas_disponibles, 
            placeholder="Elige una liga", 
            value=State.liga_seleccionada,
            on_change=State.set_liga
        ),
        rx.text(
            f"Equipos disponibles: {State.equipos_disponibles.length()}", 
            size="2", 
            color_scheme="gray"
        ),
        spacing="2"
    )

def selector_equipos() -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.text("Equipo Local", font_weight="bold"),
            rx.select(
                State.equipos_disponibles, 
                placeholder="Local", 
                value=State.equipo_local,
                on_change=State.set_local
            ),
            spacing="2"
        ),
        rx.vstack(
            rx.text("Equipo Visitante", font_weight="bold"),
            rx.select(
                State.equipos_disponibles, 
                placeholder="Visitante", 
                value=State.equipo_visitante,
                on_change=State.set_visitante
            ),
            spacing="2"
        ),
        spacing="4"
    )

def tarjeta_prediccion(stat: str) -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.heading(stat, size="4"),
            rx.hstack(
                rx.vstack(
                    rx.text("LOCAL", color_scheme="green"), 
                    rx.text(State.predicciones[stat]["local"], size="4")
                ),
                rx.vstack(
                    rx.text("PRED", color_scheme="blue"), 
                    rx.text(State.predicciones[stat]["prediccion"], size="5")
                ),
                rx.vstack(
                    rx.text("VISIT", color_scheme="red"), 
                    rx.text(State.predicciones[stat]["visitante"], size="4")
                ),
                spacing="6"
            ),
            rx.divider(),
            rx.text(
                f"Precisión: {State.predicciones[stat]['precision']}%", 
                size="2", 
                color_scheme="gray"
            ),
            spacing="3"
        ),
        padding="1em",
        width="100%"
    )

def panel_debug() -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.heading("🔧 Debug Info", size="4"),
            rx.text(f"Ligas: {State.num_ligas}", size="2"),
            rx.text(f"Partidos: {State.num_partidos}", size="2"),
            rx.text(f"Modelos: {State.num_modelos}", size="2"),
            rx.text(State.debug_info, size="2", style={"font_family": "monospace"}),
            spacing="2"
        ),
        padding="1em"
    )

def panel_principal() -> rx.Component:
    return rx.container(
        rx.vstack(
            rx.heading("🤖 FutPredict Pro", size="8", color_scheme="blue"),
            rx.text(State.mensaje, size="4", color_scheme="gray"),
            
            # Panel de debug
            panel_debug(),
            
            rx.divider(),
            rx.hstack(
                selector_liga(),
                selector_equipos(),
                spacing="8",
                align="start",
            ),
            rx.hstack(
                rx.button("🎯 Predecir", on_click=State.predecir_partido, color_scheme="blue"),
                rx.button("🚀 Descargar Datos", on_click=State.iniciar_compuesto, color_scheme="green"),
                rx.button("🧪 Usar Ejemplo", on_click=State.usar_ejemplo, color_scheme="purple"),
                spacing="4"
            ),
            rx.divider(),
            rx.cond(
                State.lista_predicciones,
                rx.grid(
                    rx.foreach(State.lista_predicciones, tarjeta_prediccion), 
                    columns="3", 
                    spacing="4"
                ),
                rx.text("Aún no hay predicciones.", color_scheme="gray")
            ),
            spacing="6"
        ),
        padding="2em",
        max_width="1200px",
        width="100%"
    )

def index() -> rx.Component:
    return rx.cond(
        State.loading,
        pantalla_carga(),
        rx.cond(
            State.datos_cargados,
            panel_principal(),
            rx.center(
                rx.vstack(
                    rx.heading("🤖 FutPredict Pro", size="8", color_scheme="blue"),
                    rx.text("Elige una opción para comenzar:", color_scheme="gray"),
                    rx.hstack(
                        rx.button(
                            "🚀 Descargar Datos Reales", 
                            on_click=State.iniciar_compuesto, 
                            color_scheme="green", 
                            size="4"
                        ),
                        rx.button(
                            "🧪 Usar Datos de Ejemplo", 
                            on_click=State.usar_ejemplo, 
                            color_scheme="purple", 
                            size="4"
                        ),
                        spacing="4"
                    ),
                    rx.text("Los datos de ejemplo son más rápidos para probar", size="2", color_scheme="gray"),
                    spacing="4"
                ),
                height="85vh"
            )
        )
    )

# ---------------------------
# App
# ---------------------------
app = rx.App(
    style={
        "@keyframes spin": {
            "from": {"transform": "rotate(0deg)"},
            "to": {"transform": "rotate(360deg)"}
        }
    }
)
app.add_page(index)

if __name__ == "__main__":
    app.run()