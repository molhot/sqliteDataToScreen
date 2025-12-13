FROM python:3

ARG UID
ARG GID

# tkinterの書き込み用フォルダを作成
RUN mkdir -p /root/.cache/fontconfig
RUN chmod -R 777 /var/cache/fontconfig

RUN apt-get update && apt-get install -y x11-apps fontconfig python3-tk
RUN apt-get install -y libx11-dev
RUN apt-get -y install locales && \
    localedef -f UTF-8 -i ja_JP ja_JP.UTF-8
ENV LANG ja_JP.UTF-8
ENV LANGUAGE ja_JP:ja
ENV LC_ALL ja_JP.UTF-8
ENV TZ JST-9
ENV TERM xterm
RUN apt-get install -y vim less

# Copy requirements.txt before setting the working directory
COPY requirements.txt ./
RUN pip install -r requirements.txt

# Set the working directory in the container
RUN groupadd -g 1000 app && useradd -u 1000 -g 1000 -m app
WORKDIR /app/src
RUN mkdir db
RUN touch db/test.db
RUN chmod 777 db

# Copy the current directory contents into the container
COPY ./app /app

RUN pip install --upgrade pip==24.0
RUN pip install --upgrade setuptools==69.5.1

# RUN pip install google-cloud-compute google-auth requests google-api-python-client configparser

# Run the Tkinter app when the container launches
# CMD ["python", "main.py"]

USER app