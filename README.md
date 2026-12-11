[![Docker Pulls](https://img.shields.io/docker/pulls/andgineer/matplotlib.svg)](https://hub.docker.com/r/andgineer/matplotlib/)[![Docker Automated build](https://img.shields.io/docker/image-size/andgineer/matplotlib)](https://hub.docker.com/r/andgineer/matplotlib)

# Lightweight Docker Container with Python Packages Matplotlib and NumPy

Alpine Linux-based [Docker container](https://hub.docker.com/r/andgineer/matplotlib) 
with pre-installed Python packages Matplotlib and NumPy.

Additionally, it includes the 'Comic Sans' font to support XKCD-style plots in Matplotlib.

## Using this image as a base

To use this container as a foundation for your Docker applications 
that require Matplotlib, add the following line to your Dockerfile:

    FROM andgineer/matplotlib

More information on how to use this image as a base can be found in the 
[Lean Python](https://github.com/andgineer/docker-lean-python?tab=readme-ov-file#using-this-image-as-a-base) documentation.

## Example

For a practical Dockerfile that employs this container for an IoT calendar application, 
refer to the [Calendar for IoT](https://github.com/andgineer/docker-iot-calendar) GitHub repository.

### Tags

* `latest` - latest Matplotlib with the default Python version
* `X.Y.Z` - Matplotlib X.Y.Z (e.g., 3.10.0) with the default Python version
* `X.Y.Z-A.B` - Matplotlib X.Y.Z with Python A.B (e.g., 3.10.0-3.12) 
* `X.Y.Z-A.B-build.N.M` - a single publish, identified by its GitHub Actions run number and attempt

Each [GitHub Release](https://github.com/andgineer/docker-matplotlib/releases)
links to its build tag on Docker Hub and records the multi-platform image digest.

## Testing the image

```sh
docker build -t matplotlib:dev .
make smoke-test
```

The test checks the installed Matplotlib and NumPy versions against `requirements.txt`,
then renders and reads back a PNG using the bundled XKCD font.
Use `make smoke-test IMAGE=<tag>` to test another image against this checkout.
