from setuptools import setup, find_packages

setup(
    name="rustchain-sdk",
    version="0.1.0",
    description="Python SDK for RustChain blockchain",
    author="whynice724-cell",
    packages=find_packages(),
    install_requires=[
        "aiohttp>=3.8.0",
    ],
    extras_require={
        "dev": ["pytest", "pytest-asyncio"],
    },
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
