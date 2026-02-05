from PIL import Image

input_path = 'frontwars.png'
output_path = 'pic/logo_transparent.png'

img = Image.open(input_path).convert("RGBA")
data = img.getdata()

threshold = 240  # hodnoty RGB >= 240 se považují za bílou

new_data = []
for item in data:
    r, g, b, a = item
    if r >= threshold and g >= threshold and b >= threshold:
        # téměř bílá → průhledná
        new_data.append((255, 255, 255, 0))
    else:
        new_data.append(item)

img.putdata(new_data)
img.save(output_path)
