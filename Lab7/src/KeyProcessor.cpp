#include "KeyProcessor.hpp"

KeyProcessor::KeyProcessor() : currentMode(Mode::NORMAL) {}

void KeyProcessor::processKey(int key) {
    switch (key) {
        case '0': currentMode = Mode::NORMAL; break;
        case '1': currentMode = Mode::INVERSION; break;
        case '2': currentMode = Mode::CANNY; break;
        case '3': currentMode = Mode::GAUSSIAN_BLUR; break;
        case '4': currentMode = Mode::GLITCH; break;
        case 'f': 
        case 'F': currentMode = Mode::FACE_DETECT; break;
    }
}

Mode KeyProcessor::getMode() const { return currentMode; }
