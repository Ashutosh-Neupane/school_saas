from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

setup(
	name="whitelabel",
	version="16.0.0",
	description="ERPNext v16 Whitelabel App",
	author="Ops Agora",
	author_email="info@opsagora.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
