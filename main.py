import os
TEXT = "Spend $14 on squeegee, bucket and soap plus $11 on flyers; offer storefront window cleaning at $30 a shop today, target 8 shops for $240 in 7 days; if shops refuse, offer $15 car-window cleaning in parking lots.\n"
path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
open(path, "w", encoding="utf-8", newline="\n").write(TEXT)
