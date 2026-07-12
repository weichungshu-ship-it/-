#include "HX711.h"
#include <Wire.h> 
#include <LiquidCrystal_I2C.h>
#include <SoftwareSerial.h>
#define DT 3
#define SCK 2
LiquidCrystal_I2C lcd(0x27,16,2);  // 設定i2c位址，一般情況就是0x27和0x3F兩種
HX711 scale;

// 校正值
float calibration_factor = 435;
SoftwareSerial BT(8,9);
void setup() {

  Serial.begin(9600);
  BT.begin(9600);
  scale.begin(DT, SCK);

  scale.set_scale(calibration_factor);
 lcd.init();                      // initialize the lcd 
  lcd.backlight();
  lcd.begin(16,2);
  scale.tare();

  Serial.println("TIME,WEIGHT");
}

void loop() {

  float timeSec = millis() / 1000.0;

  float weight = scale.get_units(5);
//避免出現負數
  if(weight<=0){
    weight = 0;
  }
  Serial.print(timeSec);

  Serial.print(",");

  Serial.println(weight);
  BT.print(weight);
  BT.println(" g");
lcd.clear();
  lcd.setCursor(0,1);
  lcd.print("mirotek-scale");
  lcd.setCursor(0, 0);  //設定游標位置 (字,行)
  lcd.print("Weight: ");
  lcd.setCursor(9, 0); 
  
  lcd.print(weight,0);
  lcd.setCursor(13, 0);
  lcd.print("g");
  
  delay(700);
}
