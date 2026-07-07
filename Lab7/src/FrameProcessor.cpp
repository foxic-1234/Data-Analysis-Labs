#include "FrameProcessor.hpp"

void FrameProcessor::process(cv::Mat& frame, Mode mode, int sliderValue, const std::vector<cv::Rect>& faces) {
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
            cv::copyMakeBorder(channels[0], channels[0], 0, 0, 10, 0, cv::BORDER_REPLICATE);
            channels[0] = channels[0](cv::Rect(0, 0, frame.cols, frame.rows));
            cv::merge(channels, frame);
            break;
        }
        case Mode::FACE_DETECT:
            // Малюємо прямокутник навколо знайденого обличчя
            for (const auto& face : faces) {
                cv::rectangle(frame, face, cv::Scalar(0, 255, 0), 2);
            }
            break;
        default: break;
    }
    
    cv::putText(frame, "Press 0-4 for effects, F for Face Detect", cv::Point(10, 30), 
                cv::FONT_HERSHEY_SIMPLEX, 0.6, cv::Scalar(0, 255, 0), 2);
}
