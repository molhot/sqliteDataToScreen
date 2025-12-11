FROM python:3
USER root

# tkinterの書き込み用フォルダを作成
RUN mkdir -p /root/.cache/fontconfig
RUN chmod -R 777 /var/cache/fontconfig


RUN apt-get update && apt-get install -y x11-apps fontconfig
RUN export DISPLAY=host.docker.internal:0.0
RUN apt-get install -y libx11-dev
RUN apt-get -y install locales && \
    localedef -f UTF-8 -i ja_JP ja_JP.UTF-8
ENV LANG ja_JP.UTF-8
ENV LANGUAGE ja_JP:ja
ENV LC_ALL ja_JP.UTF-8
ENV TZ JST-9
ENV TERM xterm
RUN apt-get install -y vim less

# Set the working directory in the container
WORKDIR /app/src

# Copy the current directory contents into the container
COPY ./app /app

COPY requirements.txt ./

RUN pip install --upgrade pip==24.0
RUN pip install --upgrade setuptools==69.5.1
RUN pip install -r requirements.txt

# RUN pip install google-cloud-compute google-auth requests google-api-python-client configparser

# Run the Tkinter app when the container launches
CMD ["python", "main.py"]