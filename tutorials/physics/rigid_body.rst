.. _doc_rigid_body:

ការប្រើប្រាស់ RigidBody
=======================

តើអ្វីជា Rigid Body?
--------------------

Rigid body គឺជាតួមួយដែលត្រូវបានគ្រប់គ្រងដោយផ្ទាល់ដោយម៉ាស៊ីនរូបវិទ្យា ដើម្បីធ្វើត្រាប់តាមឥរិយាបថនៃវត្ថុរូបវន្ត។
ដើម្បីកំណត់រូបរាងរបស់តួ វាត្រូវតែមានវត្ថុ :ref:`Shape3D <class_Shape3D>` មួយ ឬច្រើនត្រូវបានភ្ជាប់ជាមួយ។ ចំណាំថាការកំណត់ទីតាំងនៃរូបរាងទាំងនេះនឹងប៉ះពាល់ដល់ចំណុចកណ្តាលម៉ាស (center of mass) របស់តួ។

របៀបគ្រប់គ្រង Rigid Body
------------------------

ឥរិយាបថរបស់ rigid body អាចត្រូវបានផ្លាស់ប្តូរដោយកំណត់លក្ខណៈសម្បត្តិរបស់វា ដូចជាម៉ាស (mass) និងទម្ងន់ (weight)។
សម្ភារៈរូបវិទ្យា (physics material) ចាំបាច់ត្រូវបន្ថែមទៅក្នុង rigid body ដើម្បីកែសម្រួលកម្លាំងកកិត (friction) និងការលោតត្រឡប់ (bounce) របស់វា
ហើយកំណត់ថាតើវាស្រូបយក (absorbent) និង/ឬ គ្រើម (rough) ឬអត់។ លក្ខណៈសម្បត្តិទាំងនេះអាចត្រូវបានកំណត់នៅក្នុង Inspector ឬតាមរយៈកូដ។
សូមមើល :ref:`RigidBody3D <class_RigidBody3D>` និង :ref:`PhysicsMaterial <class_PhysicsMaterial>` សម្រាប់
បញ្ជីពេញលេញនៃលក្ខណៈសម្បត្តិ និងឥទ្ធិពលរបស់វា។

មានវិធីជាច្រើនដើម្បីគ្រប់គ្រងចលនារបស់ rigid body អាស្រ័យលើកម្មវិធីដែលអ្នកចង់បាន។

ប្រសិនបើអ្នកគ្រាន់តែត្រូវការដាក់ rigid body ម្តង ឧទាហរណ៍ដើម្បីកំណត់ទីតាំងដំបូងរបស់វា អ្នកអាចប្រើវិធីសាស្ត្រដែលផ្តល់ដោយ node :ref:`Node3D <class_Node3D>` ដូចជា ``set_global_transform()`` ឬ ``look_at()``។ ទោះជាយ៉ាងណាក៏ដោយ វិធីសាស្ត្រទាំងនេះមិនអាចត្រូវបានហៅរៀងរាល់ frame បានទេ បើមិនដូច្នោះទេម៉ាស៊ីនរូបវិទ្យានឹងមិនអាចធ្វើត្រាប់តាមស្ថានភាពរបស់តួបានត្រឹមត្រូវឡើយ។
ជាឧទាហរណ៍ សូមពិចារណាលើ rigid body ដែលអ្នកចង់បង្វិលដើម្បីឱ្យវាចង្អុលទៅរកវត្ថុផ្សេងទៀត។ កំហុសទូទៅមួយនៅពេលអនុវត្តឥរិយាបថប្រភេទនេះគឺការប្រើ ``look_at()`` រៀងរាល់ frame ដែលធ្វើឱ្យខូចការធ្វើត្រាប់តាមរូបវិទ្យា។ ខាងក្រោមនេះ យើងនឹងបង្ហាញពីរបៀបអនុវត្តវាឱ្យបានត្រឹមត្រូវ។

ការដែលអ្នកមិនអាចប្រើវិធីសាស្ត្រ ``set_global_transform()`` ឬ ``look_at()`` មិនមានន័យថាអ្នកមិនអាចគ្រប់គ្រង rigid body ទាំងស្រុងនោះទេ។ ផ្ទុយទៅវិញ អ្នកអាចគ្រប់គ្រងវាដោយប្រើ callback ``_integrate_forces()``។ នៅក្នុងវិធីសាស្ត្រនេះ អ្នកអាចបន្ថែម *កម្លាំង (forces)* អនុវត្ត *កម្លាំងរុញភ្លាមៗ (impulses)* ឬកំណត់ *ល្បឿន (velocity)* ដើម្បីសម្រេចបាននូវចលនាណាមួយដែលអ្នកចង់បាន។

វិធីសាស្ត្រ "look at"
----------------------

ដូចដែលបានពិពណ៌នាខាងលើ ការប្រើវិធីសាស្ត្រ ``look_at()`` របស់ Node3D មិនអាចប្រើរៀងរាល់ frame ដើម្បីតាមដានគោលដៅបានទេ។
នេះគឺជាវិធីសាស្ត្រ ``look_at()`` ផ្ទាល់ខ្លួនដែលមានឈ្មោះថា ``look_follow()`` ដែលនឹងដំណើរការជាមួយ rigid bodies៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends RigidBody3D

    var speed: float = 0.1

    func look_follow(state: PhysicsDirectBodyState3D, current_transform: Transform3D, target_position: Vector3) -> void:
        var forward_local_axis: Vector3 = Vector3(1, 0, 0)
        var forward_dir: Vector3 = (current_transform.basis * forward_local_axis).normalized()
        var target_dir: Vector3 = (target_position - current_transform.origin).normalized()
        var local_speed: float = clampf(speed, 0, acos(forward_dir.dot(target_dir)))
        if forward_dir.dot(target_dir) > 1e-4:
            state.angular_velocity = local_speed * forward_dir.cross(target_dir) / state.step

    func _integrate_forces(state):
        var target_position = $my_target_node3d_node.global_transform.origin
        look_follow(state, global_transform, target_position)

 .. code-tab:: csharp

    using Godot;

    public partial class MyRigidBody3D : RigidBody3D
    {
        private float _speed = 0.1f;
        private void LookFollow(PhysicsDirectBodyState3D state, Transform3D currentTransform, Vector3 targetPosition)
        {
            Vector3 forwardLocalAxis = new Vector3(1, 0, 0);
            Vector3 forwardDir = (currentTransform.Basis * forwardLocalAxis).Normalized();
            Vector3 targetDir = (targetPosition - currentTransform.Origin).Normalized();
            float localSpeed = Mathf.Clamp(_speed, 0.0f, Mathf.Acos(forwardDir.Dot(targetDir)));
            if (forwardDir.Dot(targetDir) > 1e-4)
            {
                state.AngularVelocity = forwardDir.Cross(targetDir) * localSpeed / state.Step;
            }
        }

        public override void _IntegrateForces(PhysicsDirectBodyState3D state)
        {
            Vector3 targetPosition = GetNode<Node3D>("MyTargetNode3DNode").GlobalTransform.Origin;
            LookFollow(state, GlobalTransform, targetPosition);
        }
    }


វិធីសាស្ត្រនេះប្រើប្រាស់លក្ខណៈសម្បត្តិ ``angular_velocity`` របស់ rigid body ដើម្បីបង្វិលតួ។
អ័ក្សសម្រាប់បង្វិលជុំវិញត្រូវបានផ្តល់ដោយផលគុណខ្វែង (cross product) រវាងទិសដៅទៅមុខបច្ចុប្បន្ន និងទិសដៅដែលចង់មើលទៅ។
``clamp`` គឺជាវិធីសាស្ត្រសាមញ្ញមួយដែលប្រើដើម្បីការពារបរិមាណនៃការបង្វិលមិនឱ្យហួសពីទិសដៅដែលចង់មើលទៅ
ព្រោះបរិមាណសរុបនៃការបង្វិលដែលត្រូវការត្រូវបានផ្តល់ដោយ arccosine នៃផលគុណស្កាលែរ (dot product)។
វិធីសាស្ត្រនេះអាចប្រើជាមួយ ``axis_lock_angular_*`` ផងដែរ។ ប្រសិនបើត្រូវការការគ្រប់គ្រងដែលមានភាពជាក់លាក់ជាងនេះ ដំណោះស្រាយដូចជាការពឹងផ្អែកលើ :ref:`class_Quaternion` អាចនឹងត្រូវការ
ដូចដែលបានពិភាក្សានៅក្នុង :ref:`doc_using_transforms`។
