int led = 13;
String inputString = "";
bool stringComplete = false;

void setup() {
  Serial.begin(9600);
  pinMode(led, OUTPUT);
}

void loop() {
  if (Serial.available()) {
    int n = Serial.parseInt(); 
    if (n > 0) {
      for (int i = 0; i < n; i++) {
        digitalWrite(led, HIGH);
        delay(500); 
        digitalWrite(led, LOW);
        delay(500); 
      }
      Serial.println(n);
    }
  }
}