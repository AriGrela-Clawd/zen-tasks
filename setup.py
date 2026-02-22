from setuptools import setup, find_packages

setup(
    name="zen-tasks",
    version="1.0.0",
    description="Gestor de tareas profesional con prioridades, categorías y seguimiento de completadas",
    author="Jazmín",
    packages=find_packages(),
    entry_points={'console_scripts': ['zen-tasks=src.cli:main']},
    python_requires='>=3.8',
)
