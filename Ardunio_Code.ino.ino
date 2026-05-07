#include <Arduino.h>

#define ADC_PIN 33

uint16_t samples[128];

void setup()
{
    Serial.begin(921600);

    analogReadResolution(12);

    Serial.println("ESP32 Oscilloscope Started");
}

void loop()
{
    // READ ADC SAMPLES

    for(int i = 0; i < 128; i++)
    {
        samples[i] = analogRead(ADC_PIN);
    }

    // FRAME HEADER

    Serial.write(0xAA);
    Serial.write(0x55);

    // SAMPLE COUNT

    Serial.write(128 & 0xFF);
    Serial.write((128 >> 8) & 0xFF);

    // SEND DATA

    for(int i = 0; i < 128; i++)
    {
        Serial.write(samples[i] & 0xFF);
        Serial.write((samples[i] >> 8) & 0xFF);
    }

    delay(20);
}