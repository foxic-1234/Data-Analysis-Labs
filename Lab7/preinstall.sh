#!/bin/bash
sudo apt update
sudo apt install libopencv-dev cmake g++ make wget -y

# Створюємо папку для моделей та завантажуємо файли нейромережі
mkdir -p models
cd models
wget -nc https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt
wget -nc https://raw.githubusercontent.com/opencv/opencv_3rdparty/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel
cd ..
