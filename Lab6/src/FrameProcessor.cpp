#include "FrameProcessor.hpp"

void FrameProcessor::process(cv::Mat& frame, Mode mode, int sliderValue) {
    // Регулювання яскравості через слайдер
    frame.convertTo(frame, -1, 1, sliderValue - 50);

    switch (mode) {
        case Mode::INVERSION:
            cv::bitwise_not(frame, frame);
            break;
        case Mode::CANNY:
            cv::cvtColor(frame, frame, cv::COLOR_BGR2GRAY);
            cv::Canny(frame, frame, 100, 200);
            break;
        case Mode::GAUSSIAN_BLUR:
            cv::GaussianBlur(frame, frame, cv::Size(15, 15), 0);
            break;
        case Mode::GLITCH: {
            std::vector<cv::Mat> channels;
            cv::split(frame, channels);
            // Зсув каналів для ефекту глітчу
            cv::copyMakeBorder(channels[0], channels[0], 0, 0, 10, 0, cv::BORDER_REPLICATE);
            channels[0] = channels[0](cv::Rect(0, 0, frame.cols, frame.rows));
            cv::merge(channels, frame);
            break;
        }
        default: break;
    }
    
    cv::putText(frame, "Press 0-4 to change mode", cv::Point(10, 30), 
                cv::FONT_HERSHEY_SIMPLEX, 0.8, cv::Scalar(0, 255, 0), 2);
}
