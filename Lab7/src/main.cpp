#include <opencv2/opencv.hpp>
#include <vector>
#include "CameraProvider.hpp"
#include "FrameProcessor.hpp"
#include "KeyProcessor.hpp"
#include "FaceDetector.hpp"

int main() {
    CameraProvider camera(0);
    FrameProcessor processor;
    KeyProcessor keys;
    
    // Ініціалізуємо детектор обличчя моделями, які ми завантажили в preinstall.sh
    FaceDetector faceDetector("models/deploy.prototxt", "models/res10_300x300_ssd_iter_140000.caffemodel");
    
    cv::namedWindow("Lab 7 Display");
    int brightnessSlider = 50;
    cv::createTrackbar("Brightness", "Lab 7 Display", &brightnessSlider, 100);

    cv::Mat frame;
    while (true) {
        // 1. Читає кадр з камери
        if (!camera.getFrame(frame)) break;

        std::vector<cv::Rect> faces;
        if (keys.getMode() == Mode::FACE_DETECT) {
            // 2. Відправляє копію кадру в Face Detector (асинхронно)
            faceDetector.processFrameAsync(frame);
            // 3. Забирає останні відомі координати обличчя
            faces = faceDetector.getFaces();
        }

        // 4. Малює координати та обробляє кадр
        processor.process(frame, keys.getMode(), brightnessSlider, faces);
        
        // 5. Відображає (imshow)
        cv::imshow("Lab 7 Display", frame);

        int key = cv::waitKey(30);
        if (key == 27) break; // ESC для виходу
        keys.processKey(key);
    }

    return 0;
}
