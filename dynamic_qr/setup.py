from setuptools import setup, find_packages

setup(
    name="dynamic_qr",
    version="0.0.1",
    description="Fonepay QR Integration",
    author="Ashutosh Neupane",
    author_email="[emailid]",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=[
        "frappe",
    ],
)
