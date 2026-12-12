:article_outdated: True

.. _doc_using_multimesh:

ការបង្កើនប្រសិទ្ធភាពដោយប្រើ MultiMeshes
=======================================

សម្រាប់ចំនួន instance ដ៏ច្រើន (រាប់ពាន់) ដែលត្រូវការដំណើរការជាបន្តបន្ទាប់
(ហើយត្រូវរក្សាការគ្រប់គ្រងក្នុងកម្រិតជាក់លាក់មួយ)
:ref:`ការប្រើប្រាស់ server ដោយផ្ទាល់ <doc_using_servers>` គឺជាការបង្កើនប្រសិទ្ធភាពដែលត្រូវបានណែនាំ។

នៅពេលដែលចំនួនវត្ថុឈានដល់រាប់សែន ឬរាប់លាន វិធីសាស្ត្រទាំងនេះមិនមានប្រសិទ្ធភាពទៀតទេ។
ទោះជាយ៉ាងណាក៏ដោយ អាស្រ័យលើតម្រូវការ នៅមានវិធីបង្កើនប្រសិទ្ធភាពមួយទៀតដែលអាចធ្វើទៅបាន។

MultiMeshes
-----------

:ref:`MultiMesh<class_MultiMesh>` គឺជាធាតុគូរមូលដ្ឋាន (draw primitive) តែមួយ ដែលអាចគូរវត្ថុរហូតដល់រាប់លាន
ក្នុងពេលតែមួយ។ វាមានប្រសិទ្ធភាពខ្លាំងណាស់ ព្រោះវាប្រើប្រាស់ផ្នែករឹង GPU ដើម្បីធ្វើកិច្ចការនេះ។

គុណវិបត្តិតែមួយគត់គឺថា គ្មានការកាត់ចោលក្រៅ *អេក្រង់* ឬ *ដែនមើលឃើញ* (frustum culling) សម្រាប់ instance នីមួយៗនោះទេ។
នេះមានន័យថា វត្ថុរាប់លាននឹងត្រូវបានគូរ *ជានិច្ច* ឬ *មិនត្រូវបានគូរទាល់តែសោះ* អាស្រ័យលើភាពមើលឃើញ
នៃ MultiMesh ទាំងមូល។ អ្នកអាចផ្តល់ visibility rect ផ្ទាល់ខ្លួនសម្រាប់ពួកវាបាន ប៉ុន្តែវានឹងតែងតែ
ជាភាពមើលឃើញបែប *ទាំងអស់ ឬគ្មានសោះ* (*all-or-none*)។

ប្រសិនបើវត្ថុមានលក្ខណៈសាមញ្ញគ្រប់គ្រាន់ (គ្រាន់តែមាន vertex ពីរបី) ជាទូទៅនេះមិនមែនជាបញ្ហាធំទេ
ព្រោះ GPU ទំនើបភាគច្រើនត្រូវបានកែសម្រួលឱ្យប្រសើរសម្រាប់ករណីប្រើប្រាស់នេះ។ ដំណោះស្រាយបណ្តោះអាសន្នមួយគឺការបង្កើត MultiMesh ជាច្រើន
សម្រាប់តំបន់ផ្សេងៗគ្នានៃពិភពហ្គេម។

អ្នកក៏អាចអនុវត្ត logic មួយចំនួននៅខាងក្នុង vertex shader បានផងដែរ (ដោយប្រើថេរដែលមានស្រាប់ ``INSTANCE_ID`` ឬ
``INSTANCE_CUSTOM``)។ សម្រាប់ឧទាហរណ៍នៃការធ្វើឱ្យវត្ថុរាប់ពាន់មានចលនានៅក្នុង MultiMesh
សូមមើលមេរៀន :ref:`Animating thousands of fish <doc_animating_thousands_of_fish>`។ ព័ត៌មាន
ទៅកាន់ shader អាចត្រូវបានផ្តល់តាមរយៈ texture (មានទម្រង់ :ref:`Image<class_Image>` ប្រភេទ floating-point
ដែលស័ក្តិសមបំផុតសម្រាប់កិច្ចការនេះ)។

ជម្រើសមួយទៀតគឺការប្រើប្រាស់ GDExtension និង C++ ដែលគួរតែមានប្រសិទ្ធភាពខ្ពស់បំផុត (អ្នកអាច
កំណត់ស្ថានភាពទាំងមូលសម្រាប់វត្ថុទាំងអស់ដោយប្រើអង្គចងចាំលីនេអ៊ែរតាមរយៈអនុគមន៍
:ref:`RenderingServer.multimesh_set_buffer() <class_RenderingServer_method_multimesh_set_buffer>`)។
តាមវិធីនេះ array អាចត្រូវបានបង្កើតដោយប្រើ thread ច្រើន រួចកំណត់ក្នុងការហៅតែមួយ ដែលផ្តល់
ប្រសិទ្ធភាព cache ខ្ពស់។

ជាចុងក្រោយ មិនចាំបាច់ឱ្យ MultiMesh instance ទាំងអស់មើលឃើញនោះទេ។ ចំនួន instance ដែលមើលឃើញអាចត្រូវបាន
គ្រប់គ្រងតាមរយៈលក្ខណៈសម្បត្តិ :ref:`MultiMesh.visible_instance_count <class_MultiMesh_property_visible_instance_count>`។
លំហូរការងារធម្មតាគឺការបម្រុងទុកចំនួន instance អតិបរមាដែលនឹងត្រូវប្រើ
បន្ទាប់មកផ្លាស់ប្តូរចំនួនដែលមើលឃើញអាស្រ័យលើចំនួនដែលត្រូវការនាពេលបច្ចុប្បន្ន។

ឧទាហរណ៍ Multimesh
-------------------

នេះគឺជាឧទាហរណ៍នៃការប្រើប្រាស់ MultiMesh ពីក្នុងកូដ។ ភាសាផ្សេងក្រៅពី GDScript អាចមាន
ប្រសិទ្ធភាពជាងសម្រាប់វត្ថុរាប់លាន ប៉ុន្តែសម្រាប់វត្ថុពីរបីពាន់ GDScript គឺគ្រប់គ្រាន់ហើយ។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends MultiMeshInstance3D


    func _ready():
        # Create the multimesh.
        multimesh = MultiMesh.new()
        # Set the format first.
        multimesh.transform_format = MultiMesh.TRANSFORM_3D
        # Set the mesh that will be duplicated.
        multimesh.mesh = BoxMesh.new()
        # Then resize (otherwise, changing the format is not allowed).
        multimesh.instance_count = 10000
        # Maybe not all of them should be visible at first.
        multimesh.visible_instance_count = 1000

        # Set the transform of the instances.
        for i in multimesh.visible_instance_count:
            multimesh.set_instance_transform(i, Transform3D(Basis(), Vector3(i * 20, 0, 0)))

 .. code-tab:: csharp C#

    using Godot;

    public partial class MyMultiMeshInstance3D : MultiMeshInstance3D
    {
        public override void _Ready()
        {
            // Create the multimesh.
            Multimesh = new MultiMesh();
            // Set the format first.
            Multimesh.TransformFormat = MultiMesh.TransformFormatEnum.Transform3D;
            // Then resize (otherwise, changing the format is not allowed)
            Multimesh.InstanceCount = 1000;
            // Maybe not all of them should be visible at first.
            Multimesh.VisibleInstanceCount = 1000;

            // Set the transform of the instances.
            for (int i = 0; i < Multimesh.VisibleInstanceCount; i++)
            {
                Multimesh.SetInstanceTransform(i, new Transform3D(Basis.Identity, new Vector3(i * 20, 0, 0)));
            }
        }
    }
