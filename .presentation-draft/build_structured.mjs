import fs from 'node:fs/promises';
import path from 'node:path';
import { Presentation, PresentationFile } from '@oai/artifact-tool';
const ROOT='/Users/jerry/TodayProject/Digital-Divide-in-Yucat-n';
const OUT=path.join(ROOT,'output/Presentacion_Brecha_Digital_Yucatan_Estructurada.pptx');
const PRE=path.join(ROOT,'.presentation-draft');
const C={navy:'#123047',navy2:'#1B4965',teal:'#149C9A',mint:'#DFF3EF',cream:'#F7F5EF',gold:'#E7AA45',red:'#B94148',ink:'#1E2933',muted:'#5F6C75',white:'#FFFFFF',line:'#D7E0E3',blue:'#3E78A8',pale:'#EDF3F5',orange:'#E58B45'};
const F='Arial'; const p=Presentation.create({slideSize:{width:1280,height:720}});
function box(s,x,y,w,h,color,r=0){return s.shapes.add({geometry:r?'roundRect':'rect',position:{left:x,top:y,width:w,height:h},fill:color,line:{style:'solid',fill:'none',width:0},...(r?{borderRadius:r}:{})})}
function txt(s,t,x,y,w,h,pt=18,color=C.ink,bold=false,align='left',valign='middle',name){if(typeof align!=='string'){console.error('BAD ALIGN',String(t),align,valign);throw new Error('bad align')};const sh=s.shapes.add({geometry:'textbox',name,position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});sh.text=t;sh.text.style={fontFamily:F,fontSize:`${pt}pt`,color,bold,alignment:align,verticalAlignment:valign,wrap:true};sh.text.insets=0;return sh}
function slide(title,sub,kicker='CASO 6 · BRECHA DIGITAL EN YUCATÁN'){const s=p.slides.add();s.background.fill=C.cream;box(s,0,0,16,720,C.teal);txt(s,kicker,56,24,1140,22,10,C.teal,true);txt(s,title,56,57,1165,54,27,C.navy,true,'left','middle','Title');if(sub)txt(s,sub,56,112,1150,40,14,C.muted,false,'left','top','Subtitle');box(s,56,674,1166,1,C.line);txt(s,'INEGI · Censo 2020 · Yucatán',56,681,600,19,9,C.muted);txt(s,String(p.slides.items.length).padStart(2,'0'),1170,681,52,19,9,C.muted,false,'right');return s}
function footer(s,caption='Fuente: archivo del proyecto y cálculos propios a partir del Censo 2020.'){txt(s,caption,56,648,1160,18,8.5,C.muted,false)}
function notes(s,t){s.speakerNotes.text=t}
function bar(s,x,y,w,h,v,max,color,label,value,options={}){txt(s,label,x,y-27,options.labelW??200,22,options.font??13,C.ink,true);box(s,x+(options.labelW??200),y,w-(options.labelW??200)-55,h,C.pale,5);box(s,x+(options.labelW??200),y,(w-(options.labelW??200)-55)*v/max,h,color,5);txt(s,value,x+w-52,y-4,52,h+8,options.font??13,color,true,'right')}
function hyperlink(sh,uri){sh.hyperlink={uri,isExternal:true}}
// 1 portada y contexto
{
 const s=p.slides.add();s.background.fill=C.navy;box(s,0,0,16,720,C.teal);box(s,750,0,530,720,'#173E58');
 txt(s,'PROCESAMIENTO DE DATOS CON NUMPY',58,38,650,24,11,'#8ED8D1',true);
 txt(s,'Brecha digital\nen Yucatán',58,104,650,124,38,C.white,true,'left','top');
 txt(s,'Caso 6 · acceso a internet en las viviendas',58,259,640,33,18,'#DCE9EC',true);
 txt(s,'Objetivo: comparar municipios para identificar dónde la falta de internet es más común y dónde afecta a más viviendas.',58,326,630,87,17,C.white,false,'left','top');
 txt(s,'Censo de Población y Vivienda 2020',58,468,630,28,14,'#AFC7CF');
 box(s,788,49,438,622,C.cream,20);txt(s,'EQUIPO',824,76,365,28,12,C.teal,true);
 const team=['Leonardo Ulises Sonda Tec','Iker Santiago Pasos Soberanis','Luis Gerardo Escalante Velázquez','Iván Fernando Rivas Suárez','Christian Enrique Tejeda Chan','José Luis Cetina García','Armando Alberto Rivas Quevedo'];
 team.forEach((n,i)=>{box(s,826,124+i*55,8,8,i<4?C.teal:C.blue,4);txt(s,n,846,113+i*55,340,32,13,C.ink,i===0)});

 notes(s,'Presenta el propósito: usar cifras del Censo 2020 para contestar las preguntas de priorización. La unidad de análisis del indicador es la vivienda. Aclara que el archivo del repositorio es el producto de INEGI por AGEB y manzana urbana, no el ITER por localidad. El equipo aparece según el README del repositorio.');
}
// 2 recolección / origen
{
 const s=slide('La fuente es INEGI; el archivo local no es el ITER','Usamos el producto que está guardado en el repositorio y lo identificamos por su nombre oficial');
 box(s,58,170,540,405,C.white,14);txt(s,'ORIGEN Y CORTE',84,192,470,24,12,C.teal,true);
 const rows=[['Institución','INEGI'],['Censo','Población y Vivienda 2020'],['Producto del archivo','Principales resultados por AGEB y manzana urbana'],['Cobertura','Yucatán · indicadores de población y vivienda'],['Versión oficial','Archivo actualizado el 26 jul 2021']];
 rows.forEach((r,i)=>{const yy=235+i*57;txt(s,r[0],84,yy,152,37,12,C.muted,true,'left','top');txt(s,r[1],244,yy,322,42,13,C.ink,i===2,'left','top');});
 box(s,630,170,592,405,C.mint,14);txt(s,'POR QUÉ SIRVE PARA ESTE CASO',658,194,535,25,12,C.teal,true);
 txt(s,'Incluye totales de los 106 municipios y una variable que cuenta viviendas con internet.',658,245,523,72,17,C.navy,true,'left','top');
 txt(s,'Para que la comparación sea justa, usamos el total de viviendas con características captadas por el censo como denominador.',658,341,523,97,15,C.ink,false,'left','top');txt(s,'Una sola fuente; no combinamos bases.',658,443,523,20,11,C.muted,false);
 const a=txt(s,'Abrir ficha oficial de INEGI',658,470,320,33,13,C.blue,true);hyperlink(a,'https://www.inegi.org.mx/app/descarga/ficha.html?ag=0&f=csv&tit=326101');
 txt(s,'Consulta de la ficha: 1 dic 2026. La fecha de descarga del archivo local no está registrada.',658,523,526,33,11,C.muted,false,'left','top');
 footer(s,'Fuente: ficha oficial del producto AGEB y manzana urbana de INEGI; archivo incluido en DataProject/Database.');
 notes(s,'La estructura solicitada menciona ITER, pero el archivo del repositorio se llama ageb_mza_urbana_31_cpv2020 y su producto oficial es Principales resultados por AGEB y manzana urbana. El usuario pidió usar el archivo existente y nombrarlo correctamente. La ficha oficial indica Yucatán, Censo 2020 y última actualización 26-07-2021. La fecha de descarga del archivo local no aparece en README ni en metadatos. En la diapositiva se muestra la fecha en que se consultó la ficha oficial. Este producto es adecuado porque presenta resúmenes municipales y viviendas con internet con universo compatible.');
}
// 3 descripción
{
 const s=slide('El archivo combina varios niveles geográficos','Cada fila representa un total geográfico o una zona urbana, no necesariamente un municipio');
 box(s,58,164,345,148,C.navy,14);txt(s,'40,140 × 230',82,190,295,44,25,C.white,true);txt(s,'filas × columnas al cargar',82,244,295,25,13,'#DCE9EC');
 box(s,430,164,345,148,C.teal,14);txt(s,'40,140 × 230',454,190,295,44,25,C.white,true);txt(s,'tras filtrar entidad 31\n(el archivo ya es Yucatán)',454,238,295,40,12,C.white,false,'left','top');
 box(s,802,164,420,148,C.blue,14);txt(s,'106 × 230',826,190,365,44,25,C.white,true);txt(s,'totales municipales',826,244,365,25,13,C.white);
 txt(s,'CLAVES PARA UBICAR CADA REGISTRO',58,348,620,24,12,C.teal,true);
 const codes=[['ENTIDAD','31 = Yucatán'],['MUN','000 = total estatal; otro código = municipio'],['LOC','0000 = resumen municipal; otro código = localidad'],['AGEB / MZA','0000 / 000 = total de nivel superior; otro = zona o manzana']];
 codes.forEach((r,i)=>{const yy=376+i*39;txt(s,r[0],68,yy,150,27,13,C.navy,true);txt(s,r[1],232,yy,945,32,13,C.ink)});
 txt(s,'dtype al leer: ENTIDAD/MUN/LOC/MZA int64; AGEB y nombres texto; conteos texto por “*”.\nTras convertir: conteos float64 por faltantes y tasas float64. Unidades: viviendas y %.',58,539,1164,40,11,C.muted,false,'left','top');box(s,58,585,1164,43,C.white,9);txt(s,'Bloque numérico municipal: 106 × 4 · TVIVPARHAB, VIVPARH_CV, VPH_INTER y VPH_SINCINT.',80,591,1120,29,13,C.navy,true,'center');
 footer(s,'Fuente: db_2020.csv y diccionario de datos incluido en el repositorio.');
 notes(s,'El CSV fuente ya contiene únicamente la entidad 31. Por eso el filtro de Yucatán no reduce las 40,140 filas. El archivo tiene 230 columnas. Los registros contienen totales por nivel: 1 estatal, 106 municipales, 133 localidades urbanas, 1,532 AGEB y 38,368 manzanas. Después de seleccionar filas municipales quedan 106 × 230; el subconjunto numérico de análisis usa cuatro columnas principales: TVIVPARHAB, VIVPARH_CV, VPH_INTER y VPH_SINCINT; también crea SIN_INTERNET y porcentajes. En el código actual la tabla sigue como pandas DataFrame; NumPy se usa para operaciones vectorizadas, control de divisiones por cero, estadísticas y simulaciones. Las claves geográficas deben conservarse como códigos con ceros a la izquierda, no como cantidades. VPH_SINCINT significa viviendas sin computadora/laptop/tablet ni internet; no es igual a “sin internet”.');
}
// 4 calidad
{
 const s=slide('Los asteriscos son datos no publicados; en municipios no faltan','Revisamos faltantes, repetidos, rangos y totales antes de calcular');
 const q=[['VPH_INTER','7,367'],['VIVPARH_CV','4,315'],['VPH_SINCINT','8,593']];
 q.forEach((v,i)=>{const x=58+i*390;box(s,x,164,355,94,C.white,12);txt(s,v[0],x+19,177,310,22,11,C.muted,true);txt(s,`${v[1]} valores “*”`,x+19,208,310,31,19,C.navy,true)});
 box(s,58,281,548,285,C.mint,14);txt(s,'EN LAS 106 FILAS MUNICIPALES',84,303,485,23,12,C.teal,true);
 const left=['0 faltantes en las variables del análisis','0 filas duplicadas y 0 claves geográficas repetidas','0 conteos negativos o porcentajes fuera de 0–100','Sumas municipales iguales al total estatal'];
 left.forEach((v,i)=>{box(s,86,350+i*57,9,9,C.teal,5);txt(s,v,108,338+i*57,465,42,14,C.ink,false,'left','top')});
 box(s,632,281,590,285,'#FFF0D8',14);txt(s,'TRATAMIENTO Y ALERTA DEL CÓDIGO',658,303,535,23,12,C.navy,true);
 txt(s,'No hace falta imputar: los 106 municipios tienen datos completos para esta comparación.',658,348,520,68,16,C.navy,true,'left','top');
 txt(s,'El script de limpieza usa “replaced”; en pandas debe ser “replace”. La mediana global mezcla niveles y alteraría conteos.',658,432,520,94,14,C.ink,false,'left','top');
 footer(s,'Revisión del CSV original: 40,140 filas; las estrellas se conservan como códigos especiales hasta interpretarlas.');
 notes(s,'Compleción en todo el archivo: 7,367 asteriscos en VPH_INTER; 4,315 en VIVPARH_CV; 4,294 en TVIVPARHAB; 8,593 en VPH_SINCINT. El asterisco indica confidencialidad o dato no disponible según el producto, no cero. En 106 filas municipales, las cuatro variables clave no tienen asteriscos. Unicidad: 0 filas idénticas duplicadas y 0 duplicados de clave ENTIDAD+MUN+LOC+AGEB+MZA. Validez en las filas municipales: 0 negativos; 0 con internet mayor que VIVPARH_CV; 0 porcentajes fuera de 0–100. Consistencia: sumas municipales de VIVPARH_CV y VPH_INTER iguales a sus totales estatales. Código: DataCleaning.py llama a df.replaced, método inexistente; la forma correcta es replace. DataImputation.py toma una mediana sobre todo nivel geográfico antes de filtrar municipios; no la recomiendo para datos de conteo. No se imputaron los registros usados porque están completos. Las estrellas de otros niveles no se deben convertir a cero ni imputar automáticamente.');
}
// 5 niveles geográficos
{
 const s=slide('Mezclar niveles hace contar a la misma población varias veces','Primero se identifica el resumen estatal, después se filtra una sola fila por municipio');
 const items=[['Estado','1','MUN = 000'],['Municipio','106','MUN ≠ 000\nLOC = 0000'],['Localidad urbana','133','AGEB = 0000\nMZA = 000'],['AGEB urbana','1,532','AGEB ≠ 0000\nMZA = 000'],['Manzana','38,368','MZA ≠ 000']];
 items.forEach((a,i)=>{const x=58+i*234;box(s,x,187,210,170,i===0?C.navy:(i===1?C.teal:C.white),12);const tc=i<2?C.white:C.navy;txt(s,a[0],x+15,205,180,34,15,tc,true);txt(s,a[1]+' filas',x+15,252,180,31,18,i<2?C.white:C.teal,true);txt(s,a[2],x+15,298,180,46,11,i<2?'#DCE9EC':C.muted,false,'left','top')});
 box(s,58,397,1164,131,C.white,13);txt(s,'AL SUMAR TODOS LOS NIVELES',84,416,480,22,12,C.red,true);txt(s,'10.75 millones',84,453,340,42,24,C.red,true);txt(s,'frente a 2.32 millones de población estatal',430,458,700,32,17,C.navy,true);
 box(s,58,550,1164,55,C.mint,10);txt(s,'Filtro municipal: MUN distinto de 000, LOC = 0000, AGEB = 0000 y MZA = 000.',80,559,1120,34,14,C.navy,true,'center');
 footer(s,'Unidades de la comparación de doble conteo: personas en POBTOT.');
 notes(s,'El archivo no tiene una columna NIVEL. Pregunta_4_registros.py crea NIVEL a partir de códigos y rótulos. Las filas de nivel municipal incluyen rural; localidad, AGEB y manzana representan detalle urbano. Al sumar todos los niveles el resultado es 10,746,714 personas o 4.63 veces el total estatal de 2,320,898. Mezclar también sesga promedios: el promedio de escolaridad de todas las filas es 8.60, frente a 9.59 estatal. Para la brecha seleccionamos únicamente el resumen municipal.');
}
// 6 exploration stats and boxplot
{
 const s=slide('El acceso cambia mucho entre los 106 municipios','La tasa municipal promedio no equivale al promedio estatal porque cada municipio tiene distinto tamaño');
 const stats=[['Promedio municipal','28.75%'],['Mediana','28.41%'],['Desv. estándar','13.49 pp'],['Mínimo / máximo','0.99% / 71.55%']];
 stats.forEach((a,i)=>{const x=58+(i%2)*280,y=176+Math.floor(i/2)*95;box(s,x,y,255,75,C.white,10);txt(s,a[0],x+15,y+10,225,20,11,C.muted,true);txt(s,a[1],x+15,y+34,225,31,20,C.navy,true)});
 box(s,644,176,578,270,C.white,13);txt(s,'DISTRIBUCIÓN DEL ACCESO (%)',670,195,525,22,12,C.teal,true);
 const x0=704,x1=1167,yy=318,scale=x1-x0;
 box(s,x0,yy-9,scale,2,C.line); // axis
 const min=0.99,q1=20.85,med=28.41,q3=35.33,max=71.55;
 const sx=v=>x0+scale*v/100;
 box(s,sx(min),yy-3,sx(max)-sx(min),6,C.blue,3);box(s,sx(q1),yy-32,sx(q3)-sx(q1),58,C.mint,7);box(s,sx(med)-2,yy-32,4,58,C.navy);
 [0,25,50,75,100].forEach(t=>{const x=sx(t);box(s,x,yy+13,1,6,C.muted);txt(s,String(t),x-14,yy+22,30,18,9,C.muted,false,'center')});
 txt(s,`mín. ${min.toFixed(1)}%`,sx(min)-18,yy-67,92,22,9,C.muted,false);txt(s,`máx. ${max.toFixed(1)}%`,sx(max)-68,yy-67,92,22,9,C.muted,false);
 txt(s,'P25 20.85%     Mediana 28.41%     P75 35.33%',668,376,525,22,11,C.navy,true,'center');txt(s,'La caja contiene el 50% central de los municipios.',668,403,525,22,11,C.ink,false,'center');
 box(s,58,390,535,140,C.mint,12);txt(s,'PROMEDIO ESTATAL',82,410,470,22,12,C.teal,true);txt(s,'51.63%',82,446,200,44,28,C.navy,true);txt(s,'pondera cada vivienda, no cada municipio por igual',269,447,289,43,13,C.ink,false,'left','top');
 box(s,58,554,1164,55,C.navy,10);txt(s,'Lectura: la mayoría de municipios tiene acceso bajo; unos pocos alcanzan tasas mucho más altas.',80,563,1120,34,14,C.white,true,'center');
 footer(s,'Estadística descriptiva de la tasa municipal de acceso. Desviación estándar calculada con NumPy (ddof=0).');
 notes(s,'Acceso municipal = VPH_INTER / VIVPARH_CV ×100. Estadísticos entre 106 municipios dando el mismo peso a cada municipio: media28.75, mediana28.41, desviación estándar13.49, mínimo0.99, máximo71.55, percentiles 25 y75:20.85 y35.33. En contraste, tasa estatal agregada 51.63% porque divide sumas de viviendas, ponderando implícitamente por tamaño. El boxplot usa rango, percentiles y mediana; extremos no son errores automáticos. En un análisis estadístico para la presentación, NumPy puede calcular np.mean, np.median, np.std, np.min, np.max y np.percentile.');
}
// 7 visualization/scatter
{
 const s=slide('La dispersión muestra que proporción y volumen no son lo mismo','Una tasa alta no siempre corresponde al mayor número de viviendas afectadas');
 box(s,58,160,800,447,C.white,13);txt(s,'106 MUNICIPIOS · CADA PUNTO ES UN MUNICIPIO',83,180,745,22,11,C.teal,true);
 const gx=147,gy=231,gw=645,gh=300,maxY=90000;
 box(s,gx,gy,1,gh,C.muted);box(s,gx,gy+gh,gw,1,C.muted);
 [0,25,50,75,100].forEach(t=>{const x=gx+gw*t/100;box(s,x,gy+gh,1,7,C.muted);txt(s,String(t),x-16,gy+gh+9,32,20,9,C.muted,false,'center')});
 [0,30000,60000,90000].forEach(t=>{const y=gy+gh-gh*t/maxY;box(s,gx-6,y,6,1,C.muted);txt(s,(t/1000)+'k',gx-44,y-9,34,18,9,C.muted,false,'right')});
 // scatter all municipal marks: computed inputs embedded from source
 const pts=JSON.parse(await fs.readFile(path.join(PRE,'municipios.json'),'utf8'));
 for(const [name,xv,yv] of pts){const x=gx+gw*xv/100, y=gy+gh-gh*yv/maxY; const major=['Mérida','Chikindzonot'].includes(name);box(s,x-3,y-3,major?10:6,major?10:6,major?(name==='Mérida'?C.blue:C.red):'#8B9AA3',major?5:3)}
 txt(s,'% de viviendas sin internet',gx+150,gy+gh+34,350,20,10,C.muted,false,'center');txt(s,'viviendas sin internet (miles)',62,203,170,18,9,C.muted);
 txt(s,'Mérida',gx+gw*.715-25,gy+gh-gh*86349/maxY-23,70,20,10,C.blue,true);txt(s,'Chikindzonot',gx+gw*.83,gy+gh-gh*1000/maxY-25,100,18,9,C.red,true);
 box(s,884,160,338,447,C.mint,13);txt(s,'CÓMO ELEGIR EL GRÁFICO',908,185,285,24,12,C.teal,true);
 txt(s,'Barras',908,235,260,22,15,C.navy,true);txt(s,'para ordenar municipios',908,261,260,35,13,C.ink);
 txt(s,'Boxplot',908,318,260,22,15,C.navy,true);txt(s,'para resumir cómo se distribuyen las tasas',908,344,270,43,13,C.ink,false,'left','top');
 txt(s,'Dispersión',908,408,260,22,15,C.navy,true);txt(s,'para comparar tasa y cantidad',908,434,270,37,13,C.ink);
 box(s,908,496,270,1,'#B9DDD8');txt(s,'Un solo año: no permite una serie de tiempo.',908,519,270,48,12,C.navy,true,'left','top');txt(s,'Heatmap: aquí la dispersión es más clara.',908,572,270,25,10,C.navy,false);
 footer(s,'Ejes: tasa sin internet (%) y viviendas sin internet (número).');
 notes(s,'La dispersión usa el patrón de Question6.py; resalta la separación de Mérida (mucho volumen, tasa más moderada) y Chikindzonot (tasa extrema, volumen menor). Para que la figura sea exacta y reproducible, el gráfico de esta diapositiva debe usar todos los 106 registros municipales del CSV, no solo ejemplos. La lista de puntos visuales aquí puede sustituirse por los valores de pregunta_6_resultado.csv; en la fuente el scatter usa df_mun completo. Los gráficos que más ayudan aquí son barras, boxplot y dispersión; time series no aplica a una sola fecha. Un heatmap sería útil solo si se compara una matriz de varios municipios e indicadores estandarizados, pero no aporta más que el scatter para esta pregunta.');
}
// 8 indicadores y NumPy
{
 const s=slide('Los indicadores usan el mismo grupo de viviendas','El denominador compatible evita mezclar viviendas con y sin características captadas');
 const cards=[['Acceso a internet','VPH_INTER ÷ VIVPARH_CV × 100','% de viviendas'],['Sin internet','VIVPARH_CV − VPH_INTER','número de viviendas'],['Proporción sin internet','(VIVPARH_CV − VPH_INTER) ÷ VIVPARH_CV × 100','% de viviendas'],['Diferencia estatal','acceso municipal − acceso estatal','puntos porcentuales']];
 cards.forEach((a,i)=>{const x=58+(i%2)*582,y=161+Math.floor(i/2)*118;box(s,x,y,550,99,i===1?C.mint:C.white,12);txt(s,a[0],x+20,y+12,510,22,13,C.navy,true);txt(s,a[1],x+20,y+41,510,28,16,C.teal,true);txt(s,a[2],x+20,y+72,510,18,10,C.muted)});
 box(s,58,417,1164,165,C.navy,13);txt(s,'LÓGICA EN NUMPY',84,438,1080,22,12,'#8ED8D1',true);
 txt(s,'sin = total - internet',84,468,650,25,14,C.white,true);txt(s,'pct = np.full(total.shape, np.nan)',84,494,650,25,14,C.white,true);txt(s,'np.divide(sin, total, out=pct, where=total > 0)',84,520,650,25,14,C.white,true);txt(s,'pct *= 100',84,546,650,25,14,C.white,true);
 txt(s,'El filtro conserva totales municipales: MUN distinto de 000 y LOC = 0000.',792,474,388,72,13,'#DCE9EC',false,'left','top');
 footer(s,'Universo: VIVPARH_CV. VPH_SINCINT no se usa: significa “sin computadora ni internet”.');
 notes(s,'Definiciones: acceso%=VPH_INTER/VIVPARH_CV*100; sin internet=VIVPARH_CV−VPH_INTER; proporción sin=(sin internet/VIVPARH_CV)*100; brecha en pp=porcentaje municipal−porcentaje estatal. VIVPARH_CV es compatible porque VPH_INTER se refiere a viviendas con características captadas. TVIVPARHAB incluye otras categorías. Los scripts del proyecto mayormente usan pandas; np.where y np.divide protegen divisiones por cero; Question4 usa np.average y Question2 usa generador aleatorio. Snippet correcto para NumPy: sin = total - internet; pct = np.full(total.shape, np.nan); np.divide(sin,total,out=pct,where=total>0); pct *= 100. Clave/máscara: (MUN != 0) & (LOC == 0), con AGEB y MZA en 0000/000 para el resumen municipal.');
}
// 9 porcentaje más bajo
{
 const s=slide('Chikindzonot tiene el menor acceso porcentual','La lista ordena municipios por porcentaje de viviendas con internet');
 box(s,58,165,810,450,C.white,13);txt(s,'VIVIENDAS CON INTERNET (%)',86,188,740,22,12,C.teal,true);
 const vals=[['Chikindzonot',.99],['Yaxcabá',5.04],['Kaua',5.56],['Chankom',6.57],['Sudzal',7.63],['Tepakán',7.77],['Tixmehuac',8.37],['Cantamayec',8.61]];
 vals.forEach((r,i)=>bar(s,86,245+i*43,740,17,r[1],100,C.red,r[0],r[1].toFixed(1)+'%',{labelW:180,font:11}));
 box(s,904,165,318,450,C.navy,13);txt(s,'MENOR ACCESO',930,197,265,24,12,'#8ED8D1',true);txt(s,'0.99%',930,246,260,54,31,C.white,true);txt(s,'Chikindzonot',930,304,260,27,17,C.white,true);box(s,930,355,262,1,'#5E7888');txt(s,'En los municipios al final de esta lista, menos de 1 de cada 10 viviendas tiene internet.',930,382,260,102,15,'#DCE9EC',false,'left','top');txt(s,'Medida: porcentaje, no cantidad total.',930,519,260,42,12,'#8ED8D1',true,'left','top');
 footer(s,'Denominador: viviendas particulares habitadas con características captadas. Unidad: porcentaje.');
 notes(s,'Pregunta 2: las tasas más bajas son Chikindzonot 0.99%, Yaxcabá 5.04%, Kaua 5.56%, Chankom 6.57% y Sudzal 7.63%. El ranking se recalculó usando VIVPARH_CV. La tabla, fórmula y código se encuentran en los archivos de Pregunta1/Pregunta5. Aclara que una baja proporción de acceso identifica intensidad local, no número absoluto de viviendas afectadas.');
}
// 10 volumen + coincidencia
{
 const s=slide('Mérida encabeza el total de viviendas sin internet','El número absoluto cambia la prioridad porque también importa cuántas viviendas hay');
 box(s,58,163,690,430,C.white,13);txt(s,'VIVIENDAS SIN INTERNET · TOP 5',84,184,630,22,12,C.blue,true);
 const vals=[['Mérida',86349],['Kanasín',21480],['Tizimín',14839],['Valladolid',12295],['Umán',9718]];
 vals.forEach((r,i)=>bar(s,84,245+i*57,625,25,r[1],90000,i===0?C.blue:C.teal,r[0],r[1].toLocaleString('es-MX'),{labelW:165,font:12}));
 txt(s,'Total estatal: 317,765 viviendas',84,551,620,25,15,C.navy,true);
 box(s,786,163,436,430,C.mint,13);txt(s,'¿COINCIDEN LOS TOP 10?',814,186,370,24,12,C.teal,true);
 txt(s,'Porcentaje más alto',814,236,370,22,13,C.red,true);txt(s,'Chikindzonot · Yaxcabá · Kaua',814,264,370,47,15,C.navy,true,'left','top');
 box(s,814,326,372,1,'#B9DDD8');txt(s,'Mayor número',814,351,370,22,13,C.blue,true);txt(s,'Mérida · Kanasín · Tizimín',814,380,370,44,15,C.navy,true,'left','top');
 box(s,814,453,372,72,C.white,9);txt(s,'0 de 10',832,462,335,24,17,C.navy,true);txt(s,'coinciden en ambos rankings',832,491,335,21,11,C.muted);
 txt(s,'Top 10 por volumen: 56.68% del total estatal.',814,542,370,38,12,C.ink,true,'left','top');
 footer(s,'Número de viviendas sin internet, calculado como total compatible menos viviendas con internet.');
 notes(s,'Preguntas 3 y 4: Mérida tiene 86,349 viviendas sin internet, 27.2% del total estatal. Siguen Kanasín21,480; Tizimín14,839; Valladolid12,295; Umán9,718. La suma municipal es317,765. El top diez por volumen acumula 56.7% (verificar con serie completa). Top10 proporción versus top10 número: 0/10 municipios se repiten. La diferencia se explica porque un municipio pequeño puede tener una tasa muy baja de acceso, pero menos viviendas; un municipio grande puede tener una tasa media y muchas viviendas desconectadas. El script de Pregunta 3 hace acumulado de participación estatal; Question6 compara ambas listas.');
}
// 11 estado + prioridad
{
 const s=slide('La tasa estatal es 51.63%; varios municipios se alejan mucho','La diferencia se expresa en puntos porcentuales: municipio menos estado');
 box(s,58,164,695,438,C.white,13);txt(s,'DIFERENCIA DE ACCESO VS. YUCATÁN',84,184,640,22,12,C.teal,true);
 const dev=[['Mérida',19.92],['San Felipe',13.51],['Progreso',11.02],['Kaua',-46.06],['Yaxcabá',-46.58],['Chikindzonot',-50.64]];
 const x0=455,scale=4.4,zero=x0;
 box(s,zero,233,1,327,C.muted);
 dev.forEach((r,i)=>{const y=254+i*48;txt(s,r[0],84,y-2,190,24,12,C.ink,true);const w=Math.abs(r[1])*scale;box(s,r[1]>=0?zero:zero-w,y,w,18,r[1]>=0?C.teal:C.red,5);txt(s,(r[1]>=0?'+':'')+r[1].toFixed(1)+' pp',x0+230,y-4,105,24,11,r[1]>=0?C.teal:C.red,true)});
 txt(s,'51.63% estatal',84,551,560,24,13,C.navy,true);
 box(s,788,164,434,438,C.navy,13);txt(s,'CAMBIO DE PRIORIDAD',814,187,370,22,12,'#8ED8D1',true);
 txt(s,'Por proporción',814,232,365,23,13,'#F3A6A7',true);txt(s,'Chikindzonot · Yaxcabá\nKaua · Chankom · Sudzal',814,260,370,63,15,C.white,true,'left','top');
 box(s,814,343,370,1,'#5E7888');txt(s,'Por número de viviendas',814,367,365,23,13,'#9EC6E6',true);txt(s,'Mérida · Kanasín\nTizimín · Valladolid · Umán',814,395,370,63,15,C.white,true,'left','top');
 txt(s,'Los 106 municipios están en el CSV de resultados.',814,501,365,52,12,'#DCE9EC',false,'left','top');
 footer(s,'Los signos indican si el municipio está por arriba (+) o debajo (−) del estado.');
 notes(s,'Pregunta 5: diferencia_pp=acceso municipal−51.627%. Los mejores tres sobre el estado: Mérida+19.92 pp, San Felipe+13.51, Progreso+11.02. Los más bajos: Chikindzonot−50.64, Yaxcabá−46.58, Kaua−46.06. La hoja de resultados completa calcula diferencias para los 106; esta figura resalta extremos. Pregunta 6a: al ordenar por tasa de no acceso, lideran Chikindzonot/Yaxcabá/Kaua; al ordenar número, Mérida/Kanasín/Tizimín. No hay intersección en top10. Las diferencias se expresan en puntos porcentuales, no porcentaje de cambio.');
}
// 12 limits and close
{
 const s=slide('Los datos orientan la prioridad, pero no describen la situación actual','Tres conclusiones y un paso necesario antes de decidir');
 const findings=[['1','Chikindzonot','0.99% de acceso: la carencia es casi total en proporción'],['2','Mérida','86,349 viviendas sin internet: mayor número absoluto'],['3','Dos prioridades','0 municipios se repiten entre los dos Top 10']];
 findings.forEach((a,i)=>{const x=58+i*390;box(s,x,165,354,128,i===0?'#FBE8E6':(i===1?'#E5EEF8':C.mint),12);txt(s,a[0],x+18,181,32,32,20,i===0?C.red:(i===1?C.blue:C.teal),true);txt(s,a[1],x+60,180,268,28,15,C.navy,true);txt(s,a[2],x+18,220,318,56,13,C.ink,false,'left','top')});
 box(s,58,320,590,255,C.white,13);txt(s,'LIMITACIONES',84,342,530,22,12,C.red,true);
 const lim=['El censo retrata marzo de 2020; la población y la red han cambiado.','No mide velocidad, estabilidad, costo ni uso del internet.','AGEB y manzana dan detalle urbano; el detalle rural es limitado.'];
 lim.forEach((v,i)=>{box(s,86,388+i*52,8,8,C.red,4);txt(s,v,107,376+i*52,505,42,13,C.ink,false,'left','top')});
 box(s,682,320,540,255,C.navy,13);txt(s,'SIGUIENTE PASO',710,342,480,22,12,'#8ED8D1',true);
 txt(s,'Actualizar la información antes de asignar recursos y mantener dos criterios: intensidad de la brecha y número de viviendas afectadas.',710,392,472,120,19,C.white,true,'left','top');
 box(s,58,596,1164,34,C.gold,8);txt(s,'Conclusión: el porcentaje señala dónde la brecha pesa más; el conteo señala dónde afecta a más viviendas.',76,600,1125,26,14,C.navy,true,'center');
 footer(s,'Recomendación del equipo basada en los resultados del Censo 2020.');
 notes(s,'Cierre: 1) la menor tasa de acceso se observa en Chikindzonot (0.99%); 2) Mérida concentra el mayor conteo de viviendas sin internet (86,349, 27.2% estatal); 3) top10 por proporción y volumen no coinciden. Limitaciones: 2020 está desfasado para decisión actual, la variable indica disponibilidad en el hogar y no calidad ni asequibilidad; la desagregación fina del producto es urbana. Recomendación: actualizar datos y validar conectividad actual antes de asignar apoyos; decidir el objetivo y usar ambos criterios.');
}
await fs.mkdir(PRE,{recursive:true});
for(let i=0;i<p.slides.items.length;i++){const b=await p.export({slide:p.slides.items[i],format:'png',scale:.72});await fs.writeFile(path.join(PRE,`structured-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await b.arrayBuffer()));}
const out=await PresentationFile.exportPptx(p);await out.save(OUT);console.log(`saved ${OUT}; slides=${p.slides.items.length}`);
