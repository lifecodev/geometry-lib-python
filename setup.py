from setuptools import setup, find_packages

setup(
    name="geometry-lib",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[],
    author="Александр Богданов",
    author_email="lifecodev@yandex.ru",
    description="Библиотека для вычисления площади фигур (круг, треугольник) с поддержкой расширения",
    python_requires=">=3.7",
)