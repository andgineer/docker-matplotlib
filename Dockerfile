FROM andgineer/lean-python:3.14.11@sha256:6b2d9d7007d84bbeeb8ffe5dcb9af7ed758c4240f3d68e21e4ac35ea06937a0c

USER root

COPY xkcd.otf /usr/share/fonts/

RUN ln -s /usr/include/locale.h /usr/include/xlocale.h \
    && apk --no-cache add musl-dev linux-headers gfortran g++ jpeg-dev zlib-dev cairo-dev

USER leanpython

COPY requirements.txt requirements.txt
RUN uv pip install -r requirements.txt
