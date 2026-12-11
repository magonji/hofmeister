#pragma TextEncoding = "UTF-8"
#pragma rtGlobals = 3

// ---- Hofmeister · 7 categóricos + rampa de 19 pasos -------------
// Los colores de las figuras de mis papers, tomados exactos de un SVG original.
// La rampa va del azul petróleo al naranja, al rojo y a un gris
// muy oscuro, muestreada en OKLab (anclas en las filas 0, 6, 12 y 18).
// El paquete de Python (hofmeister) es un port uno-a-uno de estas dos tablas:
// mismos colores, mismo orden.

Function Hofmeister_MakeColorTables()
	NewDataFolder/O root:Packages
	NewDataFolder/O/S root:Packages:Hofmeister

	Make/O/N=(7,3)/W/U hofmeister_cat
	hofmeister_cat[0][0]= 0;	hofmeister_cat[0][1]= 34181;	hofmeister_cat[0][2]= 41377	// #0085A1  petrol
	hofmeister_cat[1][0]= 46003;	hofmeister_cat[1][1]= 4112;	hofmeister_cat[1][2]= 0	// #B31000  red
	hofmeister_cat[2][0]= 16705;	hofmeister_cat[2][1]= 41377;	hofmeister_cat[2][2]= 0	// #41A100  green
	hofmeister_cat[3][0]= 60138;	hofmeister_cat[3][1]= 31868;	hofmeister_cat[3][2]= 0	// #EA7C00  orange
	hofmeister_cat[4][0]= 0;	hofmeister_cat[4][1]= 17476;	hofmeister_cat[4][2]= 46003	// #0044B3  cobalt
	hofmeister_cat[5][0]= 46003;	hofmeister_cat[5][1]= 0;	hofmeister_cat[5][2]= 31354	// #B3007A  magenta
	hofmeister_cat[6][0]= 24415;	hofmeister_cat[6][1]= 33153;	hofmeister_cat[6][2]= 24672	// #5F8160  sage

	Make/O/N=(19,3)/W/U hofmeister
	hofmeister[0][0]= 0;	hofmeister[0][1]= 34181;	hofmeister[0][2]= 41377	// #0085A1
	hofmeister[1][0]= 20817;	hofmeister[1][1]= 34695;	hofmeister[1][2]= 37522	// #518792
	hofmeister[2][0]= 30583;	hofmeister[2][1]= 34952;	hofmeister[2][2]= 33410	// #778882
	hofmeister[3][0]= 38807;	hofmeister[3][1]= 34952;	hofmeister[3][2]= 28784	// #978870
	hofmeister[4][0]= 46260;	hofmeister[4][1]= 34438;	hofmeister[4][2]= 23387	// #B4865B
	hofmeister[5][0]= 53199;	hofmeister[5][1]= 33410;	hofmeister[5][2]= 16448	// #CF8240
	hofmeister[6][0]= 60138;	hofmeister[6][1]= 31868;	hofmeister[6][2]= 0	// #EA7C00
	hofmeister[7][0]= 57825;	hofmeister[7][1]= 28013;	hofmeister[7][2]= 0	// #E16D00
	hofmeister[8][0]= 55512;	hofmeister[8][1]= 24158;	hofmeister[8][2]= 0	// #D85E00
	hofmeister[9][0]= 53199;	hofmeister[9][1]= 20303;	hofmeister[9][2]= 0	// #CF4F00
	hofmeister[10][0]= 50886;	hofmeister[10][1]= 15934;	hofmeister[10][2]= 0	// #C63E00
	hofmeister[11][0]= 48573;	hofmeister[11][1]= 11051;	hofmeister[11][2]= 0	// #BD2B00
	hofmeister[12][0]= 46003;	hofmeister[12][1]= 4112;	hofmeister[12][2]= 0	// #B31000
	hofmeister[13][0]= 39578;	hofmeister[13][1]= 7967;	hofmeister[13][2]= 4626	// #9A1F12
	hofmeister[14][0]= 33410;	hofmeister[14][1]= 9766;	hofmeister[14][2]= 6682	// #82261A
	hofmeister[15][0]= 27242;	hofmeister[15][1]= 10537;	hofmeister[15][2]= 7967	// #6A291F
	hofmeister[16][0]= 21331;	hofmeister[16][1]= 10537;	hofmeister[16][2]= 8738	// #532922
	hofmeister[17][0]= 15420;	hofmeister[17][1]= 10023;	hofmeister[17][2]= 9252	// #3C2724
	hofmeister[18][0]= 9252;	hofmeister[18][1]= 9252;	hofmeister[18][2]= 9252	// #242424

	SetDataFolder root:
End

// Aplica la categórica a las trazas del gráfico activo
Function Hofmeister_ColorTraces()
	Wave/Z ct = root:Packages:Hofmeister:hofmeister_cat
	if (!WaveExists(ct))
		Hofmeister_MakeColorTables()
		Wave ct = root:Packages:Hofmeister:hofmeister_cat
	endif
	String list = TraceNameList("", ";", 1)
	Variable i, n = ItemsInList(list), rows = DimSize(ct, 0)
	for (i = 0; i < n; i += 1)
		Variable k = mod(i, rows)
		ModifyGraph rgb($StringFromList(i, list)) = (ct[k][0], ct[k][1], ct[k][2])
	endfor
End

// Rampa continua: interpola la secuencial sobre N trazas
Function Hofmeister_RampTraces()
	Wave/Z sq = root:Packages:Hofmeister:hofmeister
	if (!WaveExists(sq))
		Hofmeister_MakeColorTables()
		Wave sq = root:Packages:Hofmeister:hofmeister
	endif
	String list = TraceNameList("", ";", 1)
	Variable i, n = ItemsInList(list), last = DimSize(sq, 0) - 1
	for (i = 0; i < n; i += 1)
		Variable p = (n > 1) ? i / (n - 1) * last : 0
		Variable lo = floor(p), hi = min(lo + 1, last), f = p - lo
		ModifyGraph rgb($StringFromList(i, list)) = (sq[lo][0]*(1-f) + sq[hi][0]*f, sq[lo][1]*(1-f) + sq[hi][1]*f, sq[lo][2]*(1-f) + sq[hi][2]*f)
	endfor
End
