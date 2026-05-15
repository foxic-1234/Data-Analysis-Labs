#ifndef KEY_PROCESSOR_HPP
#define KEY_PROCESSOR_HPP

enum class Mode { NORMAL, INVERSION, CANNY, GAUSSIAN_BLUR, GLITCH, FACE_DETECT };

class KeyProcessor {
public:
    KeyProcessor();
    void processKey(int key);
    Mode getMode() const;

private:
    Mode currentMode;
};

#endif
