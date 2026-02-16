#!/usr/bin/env python3
"""
Setup script for LIMUS
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="mus-card-game",
    version="0.51",
    author="amanuelvillanueva",
    description="LIMUS - Spanish Card Game (MUS) - Reconstructed from original v0.51 (2011)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/amanuelvillanueva/mus-card-game",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Games/Entertainment :: Board Games",
    ],
    python_requires=">=3.7",
    install_requires=[
        "pygame>=2.5.0",
    ],
)