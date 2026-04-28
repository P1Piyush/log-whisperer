from setuptools import setup

setup(
    name='log-whisperer',
    version='0.1.0',
    py_modules=['log_whisperer'],
    install_requires=[
        'rich>=13.0.0',
    ],
    entry_points={
        'console_scripts': [
            'log-whisperer=log_whisperer:main',
        ],
    },
)
