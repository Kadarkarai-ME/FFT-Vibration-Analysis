
def iso_10816_severity(rms):
    if rms <= 2.8:
        return "Zone A (Good)"
    elif rms <= 4.5:
        return "Zone B (Satisfactory)"
    elif rms <= 7.1:
        return "Zone C (Unsatisfactory)"
    else:
        return "Zone D (Unacceptable)"
