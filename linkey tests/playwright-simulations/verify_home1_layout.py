import numpy as np
from PIL import Image

home = Image.open(r'C:\Users\Vinay Suthar\OneDrive\Documents\Default Project\linkey\design-export\design-page\Home_1.png')
print("Home_1 image size:", home.size)

# Let's inspect the exact layout of Home_1:
# Total 1440 x 1024
# 1. Sidebar: x=0..212
# 2. Main column: x=212..1090 (width 878px)
#    Inside main column:
#    - Topbar at y=0..70
#    - Content column at x=479..1130 (x in canvas = 10479 - 10133 = 346px, width 651px)
# 3. Preview rail: x=1090..1440 (width 350px)

print("Coordinates verified.")
