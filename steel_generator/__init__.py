# SPDX-License-Identifier: MIT
bl_info = {"name":"SteelGenerator", "author":"iwakun", "version":(0,9,0),
           "blender":(4,3,0), "location":"3D View > Sidebar > Steel", "category":"Add Mesh"}
import bpy, bmesh, json
from pathlib import Path
from bpy.props import EnumProperty, FloatProperty, IntProperty, PointerProperty

data = json.loads(Path(__file__).with_name("profiles.json").read_text(encoding="utf8"))
choices = {k:[(p["id"],p["label"],"") for p in v["products"]] for k,v in data.items()}
products = {p["id"]:p for f in data.values() for p in f["products"]}
colors = {"mill":("黒皮",(.061,.082,.109),.62,.43),"bare":("無処理",(.23,.27,.30),.8,.38),
          "red":("防錆塗装（赤さび色）",(.405,.076,.036),0,.65),"grey":("防錆塗装（グレー）",(.245,.271,.294),0,.6),
          "zinc":("溶融亜鉛めっき",(.54,.60,.65),.77,.3),"electro":("電気亜鉛めっき",(.62,.68,.73),.87,.26)}

def sizes(self,context):
    return choices[self.family]

def reset(self,context):
    self.size = choices[self.family][0][0]

class SteelSettings(bpy.types.PropertyGroup):
    family: EnumProperty(name="種類", items=[(k,v["label"],"") for k,v in data.items()],update=reset)
    size: EnumProperty(name="断面",items=sizes)
    length: FloatProperty(name="長さ mm",default=6000,min=1)
    width: FloatProperty(name="鋼板幅 mm",default=1000,min=1)
    count: IntProperty(name="本数",default=1,min=1,max=1000)
    pitch: FloatProperty(name="X間隔 mm",default=1500,min=1)
    finish: EnumProperty(name="仕上げ",items=[(k,v[0],"") for k,v in colors.items()])

def make_mesh(p,length,width,scale):
    ratio=width/1000 if p["family"]=="plate" else 1
    vertices=[(x*ratio/scale,y/scale,z/scale) for y in (0,length) for x,z in p["points_mm"]]
    n=len(vertices)//2
    faces=list(p["cap"])+[[i+n for i in reversed(t)] for t in p["cap"]]
    split=p["outer_count"]
    for start,end in ((0,split),(split,n)):
        for i in range(start,end):
            j=start if i+1==end else i+1
            faces.append((i,j,j+n,i+n))
    mesh=bpy.data.meshes.new(p["label"])
    mesh.from_pydata(vertices,[],faces)
    bm=bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    return mesh

def mass(p,s):
    return p["unit"]*s.length/1000*(s.width/1000 if p["family"]=="plate" else 1)

class STEEL_OT_add(bpy.types.Operator):
    bl_idname="steel_generator.create"
    bl_label="鋼材を生成"
    bl_options={"REGISTER","UNDO"}

    @classmethod
    def poll(cls,c):
        return c.mode=="OBJECT"

    def execute(self,c):
        s=c.scene.steel_generator
        p=products[s.size]
        scale=1000*c.scene.unit_settings.scale_length
        mesh=make_mesh(p,s.length,s.width,scale)
        name,rgb,metal,rough=colors[s.finish]
        mat=bpy.data.materials.new("Steel · "+name)
        mat.diffuse_color=(*rgb,1)
        mat.use_nodes=True
        node=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        for key,val in (("Base Color",(*rgb,1)),("Metallic",metal),("Roughness",rough)):
            node.inputs[key].default_value=val
        mesh.materials.append(mat)
        for i in range(s.count):
            obj=bpy.data.objects.new(p["label"],mesh)
            c.collection.objects.link(obj)
            obj.location=c.scene.cursor.location.copy()
            obj.location.x+=s.pitch*i/scale
            obj["profile_id"]=s.size
            obj["reference_kg"]=mass(p,s)
        return {"FINISHED"}

class STEEL_PT_panel(bpy.types.Panel):
    bl_label="SteelGenerator"
    bl_space_type="VIEW_3D"
    bl_region_type="UI"
    bl_category="Steel"
    def draw(self,c):
        s=c.scene.steel_generator
        ui=self.layout
        for key in ("family","size","length","width","finish","count","pitch"):
            if key=="width" and s.family!="plate": continue
            ui.prop(s,key)
        ui.label(text=f"参考総質量 {mass(products[s.size],s)*s.count:,.2f} kg")
        ui.operator("steel_generator.create")

classes=(SteelSettings,STEEL_OT_add,STEEL_PT_panel)
def register():
    for cls in classes: bpy.utils.register_class(cls)
    bpy.types.Scene.steel_generator=PointerProperty(type=SteelSettings)
def unregister():
    del bpy.types.Scene.steel_generator
    for cls in reversed(classes): bpy.utils.unregister_class(cls)
