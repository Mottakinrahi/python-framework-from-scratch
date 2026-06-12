from setuptools import find_packages, setup
import io, os

NAME = "rahiframe"          # check it's not taken on pypi.org first
DESCRIPTION = "RahiFrame — A Python web framework built from scratch."
EMAIL = "mottakin.chy@gmail.com"
AUTHOR = "Mottakin Kamal Rahi"
REQUIRES_PYTHON = ">=3.6.0"
VERSION = "0.0.2"

REQUIRED = [
    "Jinja2",
    "parse",
    "requests",
    "requests-wsgi-adapter",
    "WebOb",
    "whitenoise",
]

here = os.path.abspath(os.path.dirname(__file__))

try:
    with io.open(os.path.join(here, "README.md"), encoding="utf-8") as f:
        long_description = "\n" + f.read()
except FileNotFoundError:
    long_description = DESCRIPTION

setup(
    name=NAME,
    version=VERSION,
    description=DESCRIPTION,
    long_description=long_description,
    long_description_content_type="text/markdown",
    author=AUTHOR,
    author_email=EMAIL,
    python_requires=REQUIRES_PYTHON,
    packages=find_packages(exclude=["test_*"]),
    install_requires=REQUIRED,
    license="MIT",
)