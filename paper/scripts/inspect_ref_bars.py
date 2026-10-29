import numpy as np
from PIL import Image

ref_crop = Image.open('paper/ref_bottom_crop.png')
print("Ref bottom crop size:", ref_crop.size)

# Let's inspect what bars are in ref_bottom_crop:
# In ref_img, lines 9 to 15:
# 9. Main database connection (W11 to W13) -> 0% (light blue)
# 10. App-backend integration (W11 to W14) -> 0% (light purple)
# 11. Phase 1: Sensor response (unused vs used oil) -> orange 100%
# 12. Phase 2: Baseline and threshold (3 trials each) (W13 to W16) -> 0% (light orange)
# 13. Phase 3: Device testing (W16 to W18) -> 0% (light purple)
# 14. Phase 4: IoT transmission evaluation (W8 to W18) -> 25% (yellow split: solid before W10, faint after W10 to W18)
# 15. Phase 5: Acceptability evaluation (W15 to W20) -> 0% (light yellow)

print("Look at Phase 4 in ref_img: IoT transmission evaluation:")
# It is a YELLOW bar with 25%!
# And Phase 5 is a YELLOW bar with 0%!
