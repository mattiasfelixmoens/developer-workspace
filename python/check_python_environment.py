"""
Script to check whether my development environment is ready for use.

    Step 1: Retrieve all Python packages and check the version numbers
    Step 2: Retrieve the requirements and turn them into a dict
    Step 3: Check the packages and the requirements

Author and Developer: Mattias Felix Moens
Last update: 2026, November 8
"""

# Import standard Python libraries
import platform
import sys
from importlib.metadata import PackageNotFoundError, import_module, version as get_version
from os.path import dirname, exists, join, realpath
from packaging.version import parse as version_parse
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet

# Check Python version
if version_parse(platform.python_version()) < version_parse("3.9"):
    print("❌ You need Python version 3.9 or a newer version. You now have version %s" % sys.version)
else:
    print("✅ Your Python version is %s" % platform.python_version())


# Step 1: Retrieve all Python packages and check the version numbers
def get_python_packages(package):
    """
        This function retrieves a Python dictionary containing a mapping
        of the package name (in lowercase) to its installed version.
    """
    OVERWRITE_PACKAGES_MODULES = {
        "tensorflow-cpu": ["tensorflow", "tensorflow_cpu"],
    }
    result = {}
    for p in package:
        name_modules = OVERWRITE_PACKAGES_MODULES.get(p.lower(), [p])
        version_found = None
        for name_module in name_modules:
            try:
                imported = import_module(name_module)
                version_found = getattr(imported, "__version__", None)
                if version_found is None:
                    try:
                        version_found = get_version(name_module)
                    except PackageNotFoundError:
                        version_found = None
                if version_found is not None:
                    break  # Stop if there is a version
            except ImportError:
                # Replace hyphens with underscores
                alternatieve_module = name_module.replace("-", "_")
                if alternatieve_module != name_module:
                    try:
                        imported = import_module(alternatieve_module)
                        version_found = getattr(imported, "__version__", None)
                        if version_found is None:
                            try:
                                version_found = get_version(alternatieve_module)
                            except PackageNotFoundError:
                                version_found = None
                        if version_found is not None:
                            break
                    except ImportError:
                        continue
                continue
        if version_found is None:
            version_found = "0.0"
        result[p.lower()] = version_found
    return result


# Step 2: Retrieve the requirements and turn them into a dict
def retrieve_requirements_and_create_a_dict():
    """
        This function converts the `requirements.txt` file into a Python dictionary, 
        mapping package names (in lowercase) to a specific string (e.g., ">=2.18.0,<3.0"). 
        It utilizes the `Requirement` class from `packaging.requirements`.
    """

    # Create paths
    PROJECT_PATH = dirname(realpath(__file__))
    PROJECT_PATH_TWO_UPWARDS = dirname(dirname(PROJECT_PATH))
    FILE_REQUIREMENTS = join(PROJECT_PATH_TWO_UPWARDS, "requirements.txt")
    if not exists(FILE_REQUIREMENTS):
        FILE_REQUIREMENTS = join(PROJECT_PATH, "requirements.txt")

    requirements = {}
    with open(FILE_REQUIREMENTS) as f:
        for line in f:
            # Remove comments and whitespace
            # This splits at the first '#' and takes the part before it.
            line = line.split("#", 1)[0].strip()
            if not line:
                continue
            try:
                requirement = Requirement(line)
            except Exception as e:
                print(f"Sla over vanwege error: {line} ({e})")
                continue
            # Check if marker is present
            if requirement.marker is not None and not requirement.marker.evaluate():
                continue
            # Save the package along with its corresponding version
            spec = str(requirement.specifier) if requirement.specifier else ">=0"
            requirements[requirement.name.lower()] = spec
    return requirements


# Step 3: Check the packages and the requirements
def check_packages(requirements):
    """
        This function checks whether the installed versions of
        the packages match the requirements.
    """
    installed = get_python_packages(requirements.keys())
    for package_name, specification in requirements.items():
        specifications = SpecifierSet(specification)
        actual_version = installed.get(package_name, "0.0")
        if actual_version == "N/A":
            continue
        actual_version_adjusted = version_parse(actual_version)

        # If the installed version is a pre-release, this must be approved in the specifications.
        if actual_version_adjusted.is_prerelease:
            specifications.prereleases = True
        if actual_version_adjusted not in specifications:
            print(f"❌ {package_name} {actual_version_adjusted}, install the right version {specifications}")
        else:
            print(f"✅ {package_name} {actual_version_adjusted}")


def main():
    requirements = retrieve_requirements_and_create_a_dict()
    check_packages(requirements)


if __name__ == "__main__":
    main()