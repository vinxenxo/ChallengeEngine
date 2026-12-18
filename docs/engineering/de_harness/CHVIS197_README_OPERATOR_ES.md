# CHVIS197 — Nota del operador

CHVIS195 alcanzó Godot pero se detuvo antes de capturar porque la comprobación `TYPE_INT` rechazó los `TYPE_FLOAT` devueltos por el parser JSON de Godot. CHVIS197 corrige la validación para admitir únicamente valores numéricos integrales no negativos, únicos y dentro de rango; también valida la correspondencia exacta de cada assertion. Se preservan las 18 muestras y todo el alcance funcional. Este overlay instala solo; no lanza Godot ni consume el one-shot.
