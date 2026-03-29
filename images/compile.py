import os, sys

cont = os.listdir('.')
for x in cont:
	tmp, ext = os.path.splitext(x)
	if cmp(ext, '.png') == 0:
		os.system('bmeps -c {}.png {}.eps'.format(tmp, tmp))