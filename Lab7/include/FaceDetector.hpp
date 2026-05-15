#ifndef FACE_DETECTOR_HPP
#define FACE_DETECTOR_HPP

#include <opencv2/opencv.hpp>
#include <opencv2/dnn.hpp>
#include <thread>
#include <mutex>
#include <atomic>
#include <vector>
#include <condition_variable>

class FaceDetector {
public:
    FaceDetector(const std::string& prototxt, const std::string& model);
    ~FaceDetector();
    
    void processFrameAsync(const cv::Mat& frame);
    std::vector<cv::Rect> getFaces();

private:
    void workerLoop();

    cv::dnn::Net net;
    std::thread workerThread;
    std::mutex mtx;
    std::condition_variable cv;
    std::atomic<bool> running;

    cv::Mat currentFrame;
    bool hasNewFrame;
    std::vector<cv::Rect> faces;
};

#endif
