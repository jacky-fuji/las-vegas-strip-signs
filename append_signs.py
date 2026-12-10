"""Append the matching sign collection and restore the city's existing Paris light links.

Open the sign-free city first. Run this file from Blender's Scripting workspace.
The file picker asks for Las-Vegas-Strip-Signs.blend. Files are never saved automatically.
"""
from pathlib import Path

import bpy
from bpy_extras.io_utils import ImportHelper

PARIS_RECEIVERS = "Paris | architectural floodlight receivers"
PARIS_SIGNS = (
    *(f"Paris V10 | awning menu {i}" for i in range(4)),
    "Paris V10 | court entrance inscription",
    *(f"Paris V10 | restaurant lettering {i}" for i in range(1,5)),
)
CITY_CONTROLLER = "Strip lighting | daylight to night"


def attach(scene, library):
    if not (scene.name in {"Las Vegas Strip | Full","Las Vegas Strip | Lite"} or scene.get("Edition","").startswith(("Full |","Lite |"))):
        raise ValueError("Open a Full or Lite Las Vegas Strip city first.")
    edition = "Lite" if scene.get("Edition","").startswith("Lite |") or scene.name.endswith(" | Lite") else "Full"
    name = "Sign Pack | " + edition
    if not library.is_file() or library.resolve() == Path(bpy.data.filepath).resolve():
        raise ValueError("Choose the separate Las-Vegas-Strip-Signs.blend library.")
    if bpy.app.version[:2] == (4,5) and library.name == "Las-Vegas-Strip-Signs.blend":
        library=library.with_name("Las-Vegas-Strip-Signs-4.5.blend")
        if not library.is_file():
            raise ValueError("Blender 4.5 needs Las-Vegas-Strip-Signs-4.5.blend from the same ZIP.")
    receiver = bpy.data.collections.get(PARIS_RECEIVERS)
    ctrl = scene.objects.get(CITY_CONTROLLER)
    if not receiver or ctrl is None:
        raise ValueError("This city lacks the Phase 7 light rig.")
    if any(c.name.startswith("Sign Pack | ") and c.name != name for c in scene.collection.children_recursive):
        raise ValueError("The city already has another sign pack. Open the original sign-free city.")
    root = next((c for c in scene.collection.children_recursive if c.name==name),None)
    if root is not None and root.get("Sign library version") != "1.0.1":
        raise ValueError("This scene has the previous signs. Open a fresh copy of the sign-free city to upgrade to v1.0.1.")
    loaded = root is None
    if loaded:
        with bpy.data.libraries.load(str(library),link=False) as (source,dest):
            if name not in source.collections:
                raise ValueError(f"The selected file does not contain {name}.")
            dest.collections=[name]
        root=dest.collections[0]
        if root is None:
            raise ValueError("Unable to append the sign collection.")
        if root.get("Sign library version") != "1.0.1":
            bpy.data.collections.remove(root)
            raise ValueError("Select the sign library included with v1.0.1.")
        scene.collection.children.link(root)
    corrected=0
    for key in PARIS_SIGNS:
        obj=root.all_objects.get(key)
        if obj and obj.name not in receiver.objects:
            receiver.objects.link(obj)
            corrected+=1
    # Direct ID dependencies also support custom edits to the evening control.
    # The standalone library uses a context lookup so Append does not import a
    # second lighting controller. Rebind only the known source property path.
    materials={s.material for o in root.all_objects for s in o.material_slots if s.material}
    data={*root.all_objects,*[o.data for o in root.all_objects if o.data],*materials,
          *[m.node_tree for m in materials if m.node_tree]}
    direct=0
    expected_path='objects["'+CITY_CONTROLLER+'"]["Evening"]'
    for item in data:
        if not item.animation_data:
            continue
        for curve in item.animation_data.drivers:
            for var in curve.driver.variables:
                if var.type=="CONTEXT_PROP" and var.targets[0].data_path==expected_path:
                    var.type="SINGLE_PROP"
                    target=var.targets[0]
                    target.id_type="OBJECT"
                    target.id=ctrl
                    target.data_path='["Evening"]'
                    direct+=1
    scene.frame_set(scene.frame_current)
    bpy.context.view_layer.update()
    return dict(edition=edition,objects=len(root.all_objects),appended=loaded,
                added_light_links=corrected,connected_evening_inputs=direct)


class AppendStripSigns(bpy.types.Operator, ImportHelper):
    bl_idname="scene.append_las_vegas_strip_signs"
    bl_label="Append Las Vegas Strip Signs"
    filename_ext=".blend"
    filter_glob:bpy.props.StringProperty(default="*.blend",options={"HIDDEN"})

    def execute(self,context):
        try:
            result=attach(context.scene,Path(self.filepath))
        except (ValueError,RuntimeError,OSError) as error:
            self.report({"ERROR"}, str(error))
            return {"CANCELLED"}
        self.report({"INFO"}, f"{result['edition']}: {result['objects']} signs, {result['added_light_links']} Paris light links restored.")
        return {"FINISHED"}


if __name__=="__main__":
    previous=getattr(bpy.types,"AppendStripSigns",None)
    if previous:
        bpy.utils.unregister_class(previous)
    bpy.utils.register_class(AppendStripSigns)
    bpy.ops.scene.append_las_vegas_strip_signs("INVOKE_DEFAULT")
