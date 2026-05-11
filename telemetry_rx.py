import time
from pyrf24 import RF24, RF24_PA_LOW, RF24_1MBPS

# Konfiguracja pinów: CE = GPIO22, CSN = SPI0_CE0
PIN_CE = 22
SPI_BUS = 0 

RF_CHANNEL = 76          
PAYLOAD_SIZE = 32        
PIPE_ADDRESS = b"DRON1"  

def main():
    radio = RF24(PIN_CE, SPI_BUS)
    
    if not radio.begin():
        raise RuntimeError("BŁĄD: Moduł NRF24L01 nie odpowiada. Sprawdź okablowanie (MISO/MOSI/SCK/CSN).")

    # Używamy setterów zgodnych z C++ API
    radio.setChannel(RF_CHANNEL)
    radio.setPayloadSize(PAYLOAD_SIZE)
    radio.setPALevel(RF24_PA_LOW)
    radio.setDataRate(RF24_1MBPS)
    radio.setAutoAck(False)
    radio.disableCRC()
    
    # Metoda w camelCase
    radio.openReadingPipe(1, PIPE_ADDRESS)
    
    # Aktywacja trybu PRX (Primary Receiver)
    radio.startListening()

    print(f"[INIT] NRF24L01 nasłuchuje na kanale {RF_CHANNEL}, adres: {PIPE_ADDRESS.decode('utf-8')}")
    print("[INIT] Oczekiwanie na ramki danych...\n")

    try:
        while True:
            # Flaga RX_DR
            if radio.available():
                # Pobranie bufora FIFO
                payload = radio.read()
                
                # Zrzut pamięci do HEX
                hex_dump = payload.hex(sep=' ', bytes_per_sep=1)
                print(f"[RX] {len(payload)}B | HEX: {hex_dump}")
                
            time.sleep(0.01)

    except KeyboardInterrupt:
        print("\n[STOP] Zakończono nasłuch. Zwalnianie zasobów.")
        radio.powerDown()

if __name__ == "__main__":
    main()