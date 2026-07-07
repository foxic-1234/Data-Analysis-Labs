#include "FaceDetector.hpp"
#include <chrono>

FaceDetector::FaceDetector(const std::string& prototxt, const std::string& model) 
    : running(true), hasNewFrame(false) {
    // Завантажуємо мережу
    net = cv::dnn::readNetFromCaffe(prototxt, model);
    // Запускаємо потік, який крутиться у фоні
    workerThread = std::thread(&FaceDetector::workerLoop, this);
}

FaceDetector::~FaceDetector() {
    running = false;
    cv.notify_all();
    if (workerThread.joinable()) {
        workerThread.join();
    }
}

void FaceDetector::processFrameAsync(const cv::Mat& frame) {
    std::lock_guard<std::mutex> lock(mtx);
    frame.copyTo(currentFrame);
    hasNewFrame = true;
    cv.notify_one();
}

std::vector<cv::Rect> FaceDetector::getFaces() {
    std::lock_guard<std::mutex> lock(mtx);
    return faces;
}

void FaceDetector::workerLoop() {
    while (running) {
        cv::Mat frameToProcess;
        {
            std::unique_lock<std::mutex> lock(mtx);
            // Чекаємо на новий кадр або сигнал зупинки
            cv.wait(lock, [this]() { return hasNewFrame || !running; });
            if (!running) break;
            
            currentFrame.copyTo(frameToProcess);
            hasNewFrame = false;
        }

        if (frameToProcess.empty()) continue;

        // Перетворюємо кадр у формат для мережі
        cv::Mat blob = cv::dnn::blobFromImage(frameToProcess, 1.0, cv::Size(300, 300), cv::Scalar(104.0, 177.0, 123.0));
        net.setInput(blob);
        
        // Інференс
        cv::Mat detections = net.forward();

        std::vector<cv::Rect> detectedFaces;
        cv::Mat detectionMat(detections.size[2], detections.size[3], CV_32F, detections.ptr<float>());

        // Фільтруємо обличчя з confidence > 50%
        for (int i = 0; i < detectionMat.rows; i++) {
            float confidence = detectionMat.at<float>(i, 2);
            if (confidence > 0.5) {
                int x1 = static_cast<int>(detectionMat.at<float>(i, 3) * frameToProcess.cols);
                int y1 = static_cast<int>(detectionMat.at<float>(i, 4) * frameToProcess.rows);
                int x2 = static_cast<int>(detectionMat.at<float>(i, 5) * frameToProcess.cols);
                int y2 = static_cast<int>(detectionMat.at<float>(i, 6) * frameToProcess.rows);
                detectedFaces.push_back(cv::Rect(cv::Point(x1, y1), cv::Point(x2, y2)));
            }
        }

        // Штучне навантаження, щоб показати, що UI не зависає
        std::this_thread::sleep_for(std::chrono::milliseconds(500));

        // Оновлюємо спільну змінну під м'ютексом
        {
            std::lock_guard<std::mutex> lock(mtx);
            faces = detectedFaces;
        }
    }
}
