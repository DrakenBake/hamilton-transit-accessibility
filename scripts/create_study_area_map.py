from pathlib import Path
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from pyproj import Transformer
from shapely.geometry import Point

# Run from the repository root, or alongside the supplied GeoPackage.
root=Path.cwd()
source=root/'outputs/spatial/hamilton_2021_verified_tracts.gpkg'
if not source.exists(): source=Path(__file__).resolve().parent/'hamilton_2021_verified_tracts.gpkg'
tracts=gpd.read_file(source,layer='verified_tracts')
assert len(tracts)==tracts.CTUID.nunique()==150
assert tracts.geometry.notna().all() and (~tracts.geometry.is_empty).all() and tracts.is_valid.all()
tracts=tracts.to_crs(26917)
fig,ax=plt.subplots(figsize=(8.2,7.3))
fig.subplots_adjust(left=.045,right=.955,top=.89,bottom=.15)
tracts.plot(ax=ax,color='#e5ebef',edgecolor='#697780',linewidth=.43)
tracts.dissolve().boundary.plot(ax=ax,color='#233c4b',linewidth=1.25)
# True north at the arrow location, calculated from geographic coordinates.
x0,y0,x1,y1=tracts.total_bounds
w=x1-x0; h=y1-y0
ax.set_xlim(x0-.05*w,x1+.05*w);ax.set_ylim(y0-.06*h,y1+.06*h)
ax.set_aspect('equal');ax.set_axis_off()
xa,ya=x0+.055*w,y1-.11*h
inv=Transformer.from_crs(26917,4326,always_xy=True); fwd=Transformer.from_crs(4326,26917,always_xy=True)
lon,lat=inv.transform(xa,ya); xn,yn=fwd.transform(lon,lat+.035)
ax.annotate('',xy=(xn,yn),xytext=(xa,ya),arrowprops=dict(arrowstyle='-|>',color='#233c4b',lw=1.5,mutation_scale=17))
ax.text(xn,yn+900,'N',ha='center',va='bottom',fontsize=11,fontweight='bold',color='#233c4b')
# 10 km scale in projected metres.
sx=x0+.035*w;sy=y0-.018*h
for j in range(2): ax.add_patch(plt.Rectangle((sx+j*5000,sy),5000,450,facecolor='#233c4b' if j==0 else 'white',edgecolor='#233c4b',lw=.7))
for j,label in enumerate(['0','5','10 km']): ax.text(sx+j*5000,sy-420,label,ha='center',va='top',fontsize=9,color='#233c4b')
fig.text(.06,.955,'Hamilton study area',fontsize=19,fontweight='bold',color='#233c4b')
fig.text(.06,.918,'150 validated census tracts  |  2021 geography  |  Ontario, Canada',fontsize=10,color='#52616b')
fig.legend(handles=[Patch(facecolor='#e5ebef',edgecolor='#697780',label='Census tract'),Line2D([0],[0],color='#233c4b',lw=1.5,label='Validated study-area extent')],loc='lower left',bbox_to_anchor=(.055,.075),ncol=2,frameon=False,fontsize=10)
fig.text(.06,.045,'Source: Statistics Canada, 2021 Census boundaries; project-validated tract layer.',fontsize=8.5,color='#52616b')
fig.text(.06,.023,'Projection: NAD83 / UTM zone 17N (EPSG:26917). Outline is the union of selected tracts.',fontsize=8.5,color='#52616b')
out=root/'outputs/spatial/figures' if (root/'outputs/spatial').exists() else source.parent
out.mkdir(parents=True,exist_ok=True)
fig.savefig(out/'hamilton_study_area_map.png',dpi=300,facecolor='white')
fig.savefig(out/'hamilton_study_area_map.svg',facecolor='white')
plt.close(fig)
print(out)
