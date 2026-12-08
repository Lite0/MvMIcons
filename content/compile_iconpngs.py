import os

try:
	from vtf2img import Parser
except ImportError as error:
	print("module 'vtf2img' not installed. download it here: https://github.com/julienc91/vtf2img")

path = os.path.dirname(__file__)

with os.scandir(os.path.join(path, "icons/png")) as folder:
	for entry in folder:
		if entry.is_file() and entry.name.endswith('.png'):
			print(f"deleting: icons/png/{entry.name}")
			os.remove(entry)

converted = 0
errors    = 0
with os.scandir(os.path.join(path, "icons")) as folder:
	for entry in folder:
		if entry.is_file() and entry.name.endswith('.vtf'):
			name = f"{entry.name[0 : -4]}.png"
			print(f"creating: icons/png/{name}")
			try:
				Parser(entry).get_image().save(os.path.join(path, f"icons/png/{name}"))
				converted += 1
			except TypeError as error:
				print(error)
				errors += 1

print(f"\nconverted {converted} vtfs with {errors} errors")