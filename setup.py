"""Setup script for llm-cost-calculator."""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="llm-cost-calculator",
    version="1.0.0",
    author="After Dark Systems",
    author_email="info@afterdarksys.com",
    description="Calculate and estimate costs for LLM API calls across providers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/afterdarksys/llm-cost-calculator",
    project_urls={
        "Homepage": "https://github.com/afterdarksys/llm-cost-calculator",
        "Repository": "https://github.com/afterdarksys/llm-cost-calculator",
        "Issues": "https://github.com/afterdarksys/llm-cost-calculator/issues",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries",
        "Topic :: Utilities",
    ],
    python_requires=">=3.8",
    install_requires=[
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "llm-cost=llm_cost_calculator.cli:main",
            "cost-calc=llm_cost_calculator.cli:main",
        ],
    },
    keywords=["llm", "ai", "cost", "calculator", "openai", "anthropic", "claude", "gpt", "pricing"],
    license="MIT",
)
