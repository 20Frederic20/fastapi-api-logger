from setuptools import find_packages, setup

_PACKAGE_NAME = "fastapi-api-logger"
_VERSION = "0.1.0"

with open("README.md", "r", encoding="utf-8") as f:
    _LONG_DESCRIPTION = f.read()

with open("requirements.txt", "r", encoding="utf-8") as f:
    _INSTALL_REQUIRES = f.read().splitlines()

with open("LICENSE", "r", encoding="utf-8") as f:
    _LICENSE = f.read()

setup(
    name=_PACKAGE_NAME,
    version=_VERSION,
    author="20Frederic20",
    author_email="fredericpierrothountinme@gmail.com",
    description=(
        "like drf api logger, it store request and responses logs in database"
    ),
    long_description=_LONG_DESCRIPTION,
    long_description_content_type="text/markdown",
    url="https://github.com/20Frederic20/fastapi-api-logger",
    packages=find_packages(),
    install_requires=_INSTALL_REQUIRES,
    license=_LICENSE,
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.11.8",
)
