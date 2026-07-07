#include <opencv2/opencv.hpp>
#include "CameraProvider.hpp"
#include "FrameProcessor.hpp"
#include "KeyProcessor.hpp"

int main() {
    CameraProvider camera(0);
    FrameProcessor processor;
    KeyProcessor keys;
    
    cv::namedWindow("Lab 6 Display");
    int brightnessSlider = 50;
    cv::createTrackbar("Brightness", "Lab 6 Display", &brightnessSlider, 100);

    cv::Mat frame;
    while (true) {
        if (!camera.getFrame(frame)) break;

        processor.process(frame, keys.getMode(), brightnessSlider);
        
        cv::imshow("Lab 6 Display", frame);

        int key = cv::waitKey(30);
        if (key == 27) break; // ESC для виходу
        keys.processKey(key);
    }

    return 0;
}
