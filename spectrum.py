class Spectrum():
    def __init__(self,filename):
        self.filename = filename
        self.pressure = None
        self.power = None
        self.wavelength = None
        self.counts = None

    def parse_filename(self):
        # Extract pressure and power from the filename
        parts = self.filename.split('_')
        for part in parts:
            if 'torr' in part:
                self.pressure = float(part.replace('torr', ''))