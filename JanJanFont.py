from PyQt6.QtGui import QFontDatabase

def bruno():
    brunoace =QFontDatabase.addApplicationFont("Fonts/Bruno_Ace/BrunoAce-Regular.ttf")
    return QFontDatabase.applicationFontFamilies(brunoace)[0]

def dohyeon():
    dohyeon =QFontDatabase.addApplicationFont("Fonts//Do_Hyeon/DoHyeon-Regular.ttf")
    return QFontDatabase.applicationFontFamilies(dohyeon)[0]

def chakra():
    chakra =QFontDatabase.addApplicationFont("Fonts/Chakra_Petch/ChakraPetch-Regular.ttf")
    return QFontDatabase.applicationFontFamilies(chakra)[0]