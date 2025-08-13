import matplotlib.pyplot as plt
import numpy as np

xscale = np.array([4,7,9,3])
yscale = np.array([2,9,0,5])

# markers in graph
# markers denotes the point at xaxis and yaxis
plt.plot(xscale,yscale, marker = '*')
plt.show()

# instead of '*' the following provide the marker styple
"""
'o'	Circle	
'*'	Star	
'.'	Point	
','	Pixel	
'x'	X	
'X'	X (filled)	
'+'	Plus	
'P'	Plus (filled)	
's'	Square	
'D'	Diamond	
'd'	Diamond (thin)	
'p'	Pentagon	
'H'	Hexagon	
'h'	Hexagon	
'v'	Triangle Down	
'^'	Triangle Up	
'<'	Triangle Left	
'>'	Triangle Right	
'1'	Tri Down	
'2'	Tri Up	
'3'	Tri Left	
'4'	Tri Right	
'|'	Vline	
'_'	Hline
"""

# attributes in marker
"""
ms  marker size
mfc marker face colour
mec marker edge colour
"""

# line reference 
"""
'-'	    Solid line	
':'	    Dotted line	
'--'	Dashed line	
'-.'	Dashed/dotted line
"""

# colour reference
"""
'r'	Red	
'g'	Green	
'b'	Blue	
'c'	Cyan	
'm'	Magenta	
'y'	Yellow	
'k'	Black	
'w'	White
"""

# using fmt we can select line marker and colour
# marker|line|color

plt.plot(xscale,yscale, '^--g')
plt.show()

# lines attributes

# linestyle or ls 
# line style can be dashed , dotted or dash-dotted
# syntax for linestyple -- plt.(x,y,linestyle = "dashed")
# shorter syntax -- plt.plot(x,y,ls="--")

# line color
# syntax -- plt.plot(x,y,c='r)
# -- plt.plot(x,y,color = "hotpink") -- according to color refrence or name available or hexadecimal color value

# line width
# -- plt.plot(x,y,linewidth = "10.5") - use the value required
