# Metallic and roughness share the reserved UV swatch used for both shoe logos.
gold_color=tuple(gold.node_tree.nodes['Principled BSDF'].inputs[0].default_value)
row=(colors.index(gold_color)+1)*10
packed=np.empty((256,272,4),'f')
packed[:]=[1,.82,0,1]
packed[row-4:row+4,257:271]=[1,.31,.73,1]
mask=bpy.data.images.new('Swoosh finish',width=272,height=256)
mask.colorspace_settings.name='Non-Color'
mask.pixels.foreach_set(packed.ravel());mask.update();mask.pack()
tex=nt.nodes.new('ShaderNodeTexImage');tex.image=mask
channels=nt.nodes.new('ShaderNodeSeparateColor')
nt.links.new(tex.outputs[0],channels.inputs[0])
for idx,pin in [(1,'Roughness'),(2,'Metallic')]:
 nt.links.new(channels.outputs[idx],bs.inputs[pin])
