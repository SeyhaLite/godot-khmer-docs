.. _doc_xr_room_scale:

ទំហំបន្ទប់នៅក្នុង XR (Room scale in XR)
========================================

ចំណុចសំខាន់មួយនៃគម្រោង XR គឺសមត្ថភាពក្នុងការដើរជុំវិញដោយសេរីនៅក្នុងទីធ្លាធំមួយ។
ទីធ្លានេះជារឿយៗត្រូវបានកំណត់ដោយបន្ទប់ដែលអ្នកលេងស្ថិតនៅជាក់ស្តែង ជាមួយនឹងឧបករណ៍ចាប់សញ្ញាតាមដានដែលដាក់នៅក្នុងទីធ្លានេះ។
ទោះជាយ៉ាងណាក៏ដោយ ជាមួយនឹងការមកដល់នៃ inside out tracking ទីធ្លាលេងកាន់តែធំអាចធ្វើទៅបាន។

ក្នុងនាមជាអ្នកអភិវឌ្ឍ វាបង្កើតបញ្ហាប្រឈមគួរឱ្យចាប់អារម្មណ៍មួយចំនួន។
នៅក្នុងឯកសារនេះ យើងនឹងពិនិត្យមើលបញ្ហាប្រឈមមួយចំនួនដែលអ្នកអាចជួបប្រទះ និងរៀបរាប់អំពីដំណោះស្រាយមួយចំនួន។
យើងនឹងពិភាក្សាអំពីបញ្ហា និងបញ្ហាប្រឈមសម្រាប់ហ្គេម XR អង្គុយលេង (seated XR games) នៅក្នុងឯកសារផ្សេងទៀត។

.. note::
  ជារឿយៗអ្នកអភិវឌ្ឍអង្គុយនៅតុរបស់ពួកគេខណៈពេលកំពុងបង្កើតមូលដ្ឋានគ្រឹះនៃហ្គេមរបស់ពួកគេ។
  នៅក្នុងរបៀបនេះ បញ្ហាជាមួយការអភិវឌ្ឍសម្រាប់ room scale មិនបង្ហាញខ្លួនឡើយរហូតដល់យឺតពេល។
  ដំបូន្មាននៅទីនេះគឺត្រូវចាប់ផ្តើមសាកល្បងខណៈពេលឈរ និងដើរជុំវិញឱ្យបានឆាប់តាមដែលអាចធ្វើទៅបាន។
  នៅពេលដែលអ្នកពេញចិត្តថាមូលដ្ឋានគ្រឹះរបស់អ្នករឹងមាំហើយ អ្នកអាចអភិវឌ្ឍដោយផាសុកភាពខណៈពេលអង្គុយបាន។

នៅក្នុងហ្គេមបាញ់ប្រហារបុគ្គលទីមួយបែបប្រពៃណី អ្នកលេងត្រូវបានតំណាងដោយណូដ :ref:`CharacterBody3D <class_characterbody3d>`។
ណូដនេះត្រូវបានផ្លាស់ទីដោយដំណើរការការបញ្ចូលឧបករណ៍បញ្ជា កណ្តុរ ឬក្តារចុចបែបប្រពៃណី។
កាមេរ៉ាត្រូវបានភ្ជាប់ទៅនឹងណូដនេះនៅទីតាំងប្រហែលកន្លែងដែលក្បាលរបស់អ្នកលេងនឹងស្ថិតនៅ។

ដោយអនុវត្តម៉ូដែលនេះទៅលើការរៀបចំ XR យើងបន្ថែមណូដ :ref:`XROrigin3D <class_xrorigin3d>` ជាកូនរបស់ character body
ហើយបន្ថែម :ref:`XRCamera3D <class_xrcamera3d>` ជាកូនរបស់ណូដ origin។ មើលពីសម្បកក្រៅ វាហាក់ដូចជាដំណើរការ។
ទោះជាយ៉ាងណាក៏ដោយ នៅពេលពិនិត្យឱ្យកាន់តែដិតដល់ ម៉ូដែលនេះមិនគិតគូរថามีចលនាពីរប្រភេទនៅក្នុង XR នោះទេ។
ចលនាតាមរយៈការបញ្ចូលឧបករណ៍បញ្ជា និងចលនាជាក់ស្តែងរបស់អ្នកលេងនៅក្នុងពិភពពិត។

ជាលទ្ធផល ណូដ origin មិនតំណាងឱ្យទីតាំងរបស់អ្នកលេងទេ។
វាតំណាងឱ្យចំណុចកណ្តាល ឬចំណុចចាប់ផ្តើមនៃ tracking space ដែលអ្នកលេងអាចផ្លាស់ទីបានជាក់ស្តែង។
នៅពេលអ្នកលេងដើរជុំវិញបន្ទប់របស់ពួកគេ ចលនានេះត្រូវបានតំណាងតាមរយៈការតាមដានកាសរបស់អ្នកលេង។
នៅក្នុងហ្គេម វាបកប្រែទៅជាទីតាំងនៃណូដកាមេរ៉ាដែលត្រូវបានធ្វើបច្ចុប្បន្នភាពតាមនោះ។
និយាយឱ្យចំទៅ យើងកំពុងតាមដានក្បាលដែលគ្មានខ្លួន។
លុះត្រាតែការតាមដានរាងកាយអាចប្រើបាន យើងមិនមានព័ត៌មានអំពីទីតាំង ឬទិសដៅនៃរាងកាយរបស់អ្នកលេងឡើយ។

.. image:: img/XRRoomCenterWalk.gif

បញ្ហាដំបូងដែលវាបង្កឡើងគឺច្បាស់ណាស់។
នៅពេលអ្នកលេងផ្លាស់ទីដោយការបញ្ចូលឧបករណ៍បញ្ជា យើងអាចប្រើវិធីសាស្ត្រដូចគ្នានឹងហ្គេមធម្មតា ហើយផ្លាស់ទីអ្នកលេងទៅទិសដៅខាងមុខ។
ទោះជាយ៉ាងណាក៏ដោយ អ្នកលេងមិនស្ថិតនៅកន្លែងដែលយើងគិតថាពួកគេនៅនោះទេ ហើយនៅពេលយើងផ្លាស់ទីទៅមុខ យើងកំពុងពិនិត្យមើលការប៉ះទង្គិចនៅទីតាំងខុស។

.. image:: img/XRRoomWalkOffCliff.gif

បញ្ហាទីពីរបង្ហាញខ្លួនយ៉ាងច្បាស់នៅពេលអ្នកលេងដើរឆ្ងាយពីចំណុចកណ្តាលនៃ tracking space ហើយប្រើការបញ្ចូលឧបករណ៍បញ្ជាដើម្បីបង្វិល។
ប្រសិនបើយើងបង្វិល character body របស់យើង អ្នកលេងនឹងត្រូវបានផ្លាស់ទីជុំវិញបន្ទប់ជារង្វង់។

.. image:: img/XRRoomRotateOrigin.gif

ប្រសិនបើយើងដោះស្រាយបញ្ហាខាងលើ យើងនឹងឃើញបញ្ហាទីបី។
នៅពេលផ្លូវសម្រាប់អ្នកលេងត្រូវបានបិទនៅក្នុងពិភពនិម្មិត អ្នកលេងនៅតែអាចផ្លាស់ទីទៅមុខបានជាក់ស្តែង។

.. image:: img/XRRoomWalkWall.gif

យើងនឹងមើលការដោះស្រាយបញ្ហាពីរដំបូងជាមួយដំណោះស្រាយពីរដាច់ដោយឡែកពីគ្នា ហើយបន្ទាប់មកពិភាក្សាអំពីការដោះស្រាយបញ្ហាទីបី។

ដំណោះស្រាយផ្តោតលើ Origin (Origin centric solution)
--------------------------------------------------

ក្រឡេកមើលវិធីសាស្ត្រដំបូងសម្រាប់ដោះស្រាយបញ្ហានេះ យើងនឹងផ្លាស់ប្តូររចនាសម្ព័ន្ធរបស់យើង។
នេះគឺជាវិធីសាស្ត្រដែលបច្ចុប្បន្នត្រូវបានអនុវត្តនៅក្នុង XR Tools។

.. image:: img/xr_room_scale_origin_body.webp

នៅក្នុងការរៀបចំនេះ យើងកំណត់ character body ជា top level ដើម្បីកុំឱ្យវាផ្លាស់ទីជាមួយ origin។

យើងក៏មានណូដជំនួយដែលប្រាប់យើងពីកន្លែងដែលសន្លាក់ករបស់យើងស្ថិតនៅទាក់ទងនឹងកាមេរ៉ារបស់យើង។
យើងប្រើវាដើម្បីកំណត់កន្លែងដែលចំណុចកណ្តាលរាងកាយរបស់យើងស្ថិតនៅ។

ឥឡូវនេះការដំណើរការចលនាតួអង្គរបស់យើងត្រូវបានធ្វើឡើងជាបីជំហាន។

.. note::
  `គម្រោងសាកល្បង Origin centric movement <https://github.com/godotengine/godot-demo-projects/tree/master/xr/openxr_origin_centric_movement>`__ មានឧទាហរណ៍លម្អិតបន្ថែមទៀតនៃបច្ចេកទេសដែលបានពិពណ៌នាខាងក្រោម។

ជំហានទី 1
---------

នៅក្នុងជំហានដំបូង យើងនឹងដំណើរការចលនាជាក់ស្តែងរបស់អ្នកលេង។
យើងកំណត់កន្លែងដែលអ្នកលេងស្ថិតនៅឥឡូវនេះ ហើយព្យាយាមផ្លាស់ទី character body របស់យើងទៅទីនោះ។

.. code-block:: gdscript

  func _process_on_physical_movement(delta):
    # Remember our current velocity, we'll apply that later
    var current_velocity = $CharacterBody3D.velocity

    # Remember where our player body currently is
    var org_player_body: Vector3 = $CharacterBody3D.global_transform.origin

    # Determine where our player body should be
    var player_body_location: Vector3 = $XRCamera3D.transform * $XRCamera3D/Neck.transform.origin
    player_body_location.y = 0.0
    player_body_location = global_transform * player_body_location

    # Attempt to move our character
    $CharacterBody3D.velocity = (player_body_location - org_player_body) / delta
    $CharacterBody3D.move_and_slide()

    # Set back to our current value
    $CharacterBody3D.velocity = current_velocity

    # Check if we managed to move all the way, ignoring height change
    var movement_left = player_body_location - $CharacterBody3D.global_transform.origin
    movement_left.y = 0.0
    if (movement_left).length() > 0.01:
      # We'll talk more about what we'll do here later on
      return true
    else:
      return false

  func _physics_process(delta):
    var is_colliding = _process_on_physical_movement(delta)

សូមចំណាំថាយើងកំពុងត្រឡប់ ``true`` ពីអនុគមន៍ ``_process_on_physical_movement`` របស់យើងនៅពេលដែលយើងមិនអាចផ្លាស់ទីអ្នកលេងរបស់យើងទៅដល់ទីបញ្ចប់។

ជំហានទី 2
---------

ជំហានទីពីរគឺត្រូវគ្រប់គ្រងការបង្វិលរបស់អ្នកលេងដែលជាលទ្ធផលនៃការបញ្ចូលរបស់អ្នកប្រើប្រាស់។

ដោយសារការបញ្ចូលដែលបានប្រើអាចខុសគ្នាដោយផ្អែកលើតម្រូវការរបស់អ្នក យើងគ្រាន់តែហៅអនុគមន៍ ``_get_rotational_input`` ប៉ុណ្ណោះ។
អនុគមន៍នេះគួរតែទទួលបានការបញ្ចូលចាំបាច់ ហើយត្រឡប់ល្បឿនបង្វិលគិតជារ៉ាដ្យង់ក្នុងមួយវិនាទី។

.. note::
  សម្រាប់ឧទាហរណ៍របស់យើង យើងនឹងរក្សាវាឱ្យសាមញ្ញ និងត្រង់។
  យើងនឹងមិនព្រួយបារម្ភអំពីមុខងារផាសុកភាពដូចជា snap turning និងការអនុវត្ត vignette ទេ។
  យើងសូមណែនាំយ៉ាងខ្លាំងឱ្យអនុវត្តមុខងារផាសុកភាពបែបនេះ។

.. code-block:: gdscript

  func _get_rotational_input() -> float:
    # Implement this function to return rotation in radians per second.
    return 0.0

  func _copy_player_rotation_to_character_body():
    # We only copy our forward direction to our character body, we ignore tilt
    var camera_forward: Vector3 = -$XRCamera3D.global_transform.basis.z
    var body_forward: Vector3 = Vector3(camera_forward.x, 0.0, camera_forward.z)

    $CharacterBody3D.global_transform.basis = Basis.looking_at(body_forward, Vector3.UP)

  func _process_rotation_on_input(delta):
    var t1 := Transform3D()
    var t2 := Transform3D()
    var rot := Transform3D()

    # We are going to rotate the origin around the player
    var player_position = $CharacterBody3D.global_transform.origin - global_transform.origin

    t1.origin = -player_position
    t2.origin = player_position
    rot = rot.rotated(Vector3(0.0, 1.0, 0.0), _get_rotational_input() * delta)
    global_transform = (global_transform * t2 * rot * t1).orthonormalized()

    # Now ensure our player body is facing the correct way as well
    _copy_player_rotation_to_character_body()

  func _physics_process(delta):
    var is_colliding = _process_on_physical_movement(delta)
    if !is_colliding:
      _process_rotation_on_input(delta)

.. note::
  យើងបានបន្ថែមការហៅសម្រាប់ដំណើរការការបង្វិលរបស់យើងទៅក្នុង physics process របស់យើង ប៉ុន្តែយើងកំពុងប្រតិបត្តិវាតែប្រសិនបើយើងអាចផ្លាស់ទីអ្នកលេងរបស់យើងបានពេញលេញប៉ុណ្ណោះ។
  នេះមានន័យថាប្រសិនបើអ្នកលេងផ្លាស់ទីទៅកន្លែងដែលពួកគេមិនគួរទៅ យើងមិនដំណើរការចលនាបន្ថែមទៀតទេ។

ជំហានទី 3
---------

ជំហានទីបី និងចុងក្រោយគឺការផ្លាស់ទីអ្នកលេងទៅមុខ ថយក្រោយ ឬចំហៀងដែលជាលទ្ធផលនៃការបញ្ចូលរបស់អ្នកប្រើប្រាស់។

ដូចគ្នានឹងការបង្វិលដែរ ការបញ្ចូលខុសគ្នាពីគម្រោងមួយទៅគម្រោងមួយ ដូច្នេះយើងគ្រាន់តែហៅអនុគមន៍ ``_get_movement_input`` ប៉ុណ្ណោះ។
អនុគមន៍នេះគួរតែទទួលបានការបញ្ចូលចាំបាច់ ហើយត្រឡប់ directional vector ដែលធ្វើមាត្រដ្ឋានទៅនឹងល្បឿនដែលត្រូវការ។

.. note::
  ដូចគ្នានឹងការបង្វិលដែរ យើងកំពុងរក្សាវាឱ្យសាមញ្ញ។ នៅទីនេះផងដែរ វាត្រូវបានណែនាំឱ្យពិនិត្យមើលការបន្ថែមការកំណត់ផាសុកភាព។

.. code-block:: gdscript

  var gravity = ProjectSettings.get_setting("physics/3d/default_gravity")

  func _get_movement_input() -> Vector2:
    # Implement this to return requested directional movement in meters per second.
    return Vector2()

  func _process_movement_on_input(delta):
    # Remember where our player body currently is
    var org_player_body: Vector3 = $CharacterBody3D.global_transform.origin

    # We start with applying gravity
    $CharacterBody3D.velocity.y -= gravity * delta

    # Now we add in our movement
    var input: Vector2 = _get_movement_input()
    var movement: Vector3 = ($CharacterBody3D.global_transform.basis * Vector3(input.x, 0, input.y))
    $CharacterBody3D.velocity.x = movement.x
    $CharacterBody3D.velocity.z = movement.z

    # Attempt to move our player
    $CharacterBody3D.move_and_slide()

    # And now apply the actual movement to our origin
    global_transform.origin += $CharacterBody3D.global_transform.origin - org_player_body

  func _physics_process(delta):
    var is_colliding = _process_on_physical_movement(delta)
    if !is_colliding:
      _process_rotation_on_input(delta)
      _process_movement_on_input(delta)

ដំណោះស្រាយផ្តោតលើ Character body (Character body centric solution)
------------------------------------------------------------------

នៅក្នុងការរៀបចំនេះ យើងនឹងរក្សា character body របស់យើងជា root node ហើយដូច្នេះវាកាន់តែងាយស្រួលក្នុងការរួមបញ្ចូលជាមួយមេកានិចហ្គេមបែបប្រពៃណី។

.. image:: img/xr_room_scale_character_body.webp

នៅទីនេះយើងមាន character body ស្តង់ដារជាមួយ collision shape និងណូដ XR origin និងកាមេរ៉ារបស់យើងជាកូនធម្មតា។
យើងក៏មានណូដជំនួយ neck របស់យើងផងដែរ។

ការដំណើរការចលនាតួអង្គរបស់យើងត្រូវបានធ្វើឡើងក្នុងបីជំហានដូចគ្នា ប៉ុន្តែត្រូវបានអនុវត្តខុសគ្នាបន្តិចបន្តួច។

.. note::
  `គម្រោងសាកល្បង Character centric movement <https://github.com/godotengine/godot-demo-projects/tree/master/xr/openxr_character_centric_movement>`__ មានឧទាហរណ៍លម្អិតបន្ថែមទៀតនៃបច្ចេកទេសដែលបានពិពណ៌នាខាងក្រោម។

ជំហានទី 1
---------

នៅក្នុងវិធីសាស្ត្រនេះ ជំហានទី 1 គឺជាកន្លែងដែលភាពអស្ចារ្យទាំងអស់កើតឡើង។
ដូចគ្នានឹងវិធីសាស្ត្រមុនរបស់យើងដែរ យើងនឹងអនុវត្តចលនាជាក់ស្តែងរបស់យើងទៅលើ character body
ប៉ុន្តែយើងនឹងទប់ទល់នឹងចលនានោះនៅលើណូដ origin។

វានឹងធានាថាទីតាំងរបស់អ្នកលេងនៅតែធ្វើសមកាលកម្មជាមួយទីតាំងរបស់ character body។

.. code-block:: gdscript

  # Helper variables to keep our code readable
  @onready var origin_node = $XROrigin3D
  @onready var camera_node = $XROrigin3D/XRCamera3D
  @onready var neck_position_node = $XROrigin3D/XRCamera3D/Neck

  func _process_on_physical_movement(delta) -> bool:
    # Remember our current velocity, we'll apply that later
    var current_velocity = velocity

    # Start by rotating the player to face the same way our real player is
    var camera_basis: Basis = origin_node.transform.basis * camera_node.transform.basis
    var forward: Vector2 = Vector2(camera_basis.z.x, camera_basis.z.z)
    var angle: float = forward.angle_to(Vector2(0.0, 1.0))

    # Rotate our character body
    transform.basis = transform.basis.rotated(Vector3.UP, angle)

    # Reverse this rotation our origin node
    origin_node.transform = Transform3D().rotated(Vector3.UP, -angle) * origin_node.transform

    # Now apply movement, first move our player body to the right location
    var org_player_body: Vector3 = global_transform.origin
    var player_body_location: Vector3 = origin_node.transform * camera_node.transform * neck_position_node.transform.origin
    player_body_location.y = 0.0
    player_body_location = global_transform * player_body_location

    velocity = (player_body_location - org_player_body) / delta
    move_and_slide()

    # Now move our XROrigin back
    var delta_movement = global_transform.origin - org_player_body
    origin_node.global_transform.origin -= delta_movement

    # Return our value
    velocity = current_velocity

    if (player_body_location - global_transform.origin).length() > 0.01:
      # We'll talk more about what we'll do here later on
      return true
    else:
      return false

  func _physics_process(delta):
    var is_colliding = _process_on_physical_movement(delta)

ជាខ្លឹមសារ កូដខាងលើនឹងផ្លាស់ទី character body ទៅកន្លែងដែលអ្នកលេងស្ថិតនៅ ហើយបន្ទាប់មកផ្លាស់ទីណូដ origin ត្រឡប់មកវិញក្នុងបរិមាណស្មើគ្នា។
លទ្ធផលគឺថាអ្នកលេងនៅតែស្ថិតនៅចំកណ្តាលពីលើ character body។

យើងចាប់ផ្តើមដោយការអនុវត្តការបង្វិល។
Character body គួរតែបែរមុខទៅកន្លែងដែលអ្នកលេងកំពុងមើលនៅ frame មុន។
យើងគណនាទិសដៅកាមេរ៉ារបស់យើងនៅក្នុងលំហនៃ character body។
ឥឡូវនេះយើងអាចគណនាមុំដែលអ្នកលេងបានបង្វិលក្បាលរបស់ពួកគេ។
យើងបង្វិល character body របស់យើងក្នុងបរិមាណដូចគ្នា ដើម្បីឱ្យ character body របស់យើងបែរមុខទៅទិសដៅដូចគ្នានឹងអ្នកលេង។
ហើយបន្ទាប់មកយើងបញ្ច្រាសការបង្វិលនៅលើណូដ origin ដើម្បីឱ្យកាមេរ៉ាតម្រឹមជាមួយអ្នកលេងម្តងទៀត។

សម្រាប់ចលនា យើងធ្វើដូចគ្នាភាគច្រើន។
Character body គួរតែស្ថិតនៅកន្លែងដែលអ្នកលេងកំពុងឈរនៅ frame មុន។
យើងគណនាថាតើអ្នកលេងបានផ្លាស់ទីប៉ុន្មានពីទីតាំងនេះ។
បន្ទាប់មកយើងព្យាយាមផ្លាស់ទី character body ទៅទីតាំងនេះ។

ដោយសារអ្នកលេងអាចប៉ះនឹង collision body ហើយត្រូវបានបញ្ឈប់ យើងគ្រាន់តែផ្លាស់ទីចំណុច origin ត្រឡប់មកវិញតាមបរិមាណដែលយើងបានផ្លាស់ទី character body ពិតប្រាកដប៉ុណ្ណោះ។
ដូច្នេះអ្នកលេងអាចផ្លាស់ទីចេញពីទីតាំងនេះ ប៉ុន្តែវានឹងត្រូវបានឆ្លុះបញ្ចាំងនៅក្នុងទីតាំងរបស់អ្នកលេង។

ដូចគ្នានឹងដំណោះស្រាយមុនរបស់យើងដែរ យើងត្រឡប់ true ប្រសិនបើនេះជាករណី។

ជំហានទី 2
---------

នៅក្នុងជំហាននេះ យើងអនុវត្តការបង្វិលដោយផ្អែកលើការបញ្ចូលឧបករណ៍បញ្ជាម្តងទៀត។
ទោះជាយ៉ាងណាក៏ដោយ ក្នុងករណីនេះ កូដគឺស្ទើរតែដូចគ្នាបេះបិទទៅនឹងរបៀបដែលគេអនុវត្តរឿងនេះនៅក្នុងហ្គេមបុគ្គលទីមួយធម្មតា។

ដោយសារការបញ្ចូលដែលបានប្រើអាចខុសគ្នាដោយផ្អែកលើតម្រូវការរបស់អ្នក យើងគ្រាន់តែហៅអនុគមន៍ ``_get_rotational_input`` ប៉ុណ្ណោះ។
អនុគមន៍នេះគួរតែទទួលបានការបញ្ចូលចាំបាច់ ហើយត្រឡប់ល្បឿនបង្វិលគិតជារ៉ាដ្យង់ក្នុងមួយវិនាទី។

.. code-block:: gdscript

  func _get_rotational_input() -> float:
    # Implement this function to return rotation in radians per second.
    return 0.0

  func _process_rotation_on_input(delta):
    rotation.y += _get_rotational_input() * delta

  func _physics_process(delta):
    var is_colliding = _process_on_physical_movement(delta)
    if !is_colliding:
      _process_rotation_on_input(delta)


ជំហានទី 3
---------

សម្រាប់ជំហានទីបី យើងអនុវត្តចលនាដោយផ្អែកលើការបញ្ចូលឧបករណ៍បញ្ជាម្តងទៀត។
ទោះជាយ៉ាងណាក៏ដោយ ដូចគ្នានឹងជំហានទី 2 ដែរ ឥឡូវនេះយើងអាចអនុវត្តរឿងនេះដូចដែលយើងធ្វើនៅក្នុងហ្គេមបុគ្គលទីមួយធម្មតា។

ដូចគ្នានឹងការបង្វិលដែរ ការបញ្ចូលខុសគ្នាពីគម្រោងមួយទៅគម្រោងមួយ ដូច្នេះយើងគ្រាន់តែហៅអនុគមន៍ ``_get_movement_input`` ប៉ុណ្ណោះ។
អនុគមន៍នេះគួរតែទទួលបានការបញ្ចូលចាំបាច់ ហើយត្រឡប់ directional vector ដែលធ្វើមាត្រដ្ឋានទៅនឹងល្បឿនដែលត្រូវការ។

.. code-block:: gdscript

  func _get_movement_input() -> Vector2:
    # Implement this to return requested directional movement in meters per second.
    return Vector2()

  func _process_movement_on_input(delta):
    var movement_input = _get_movement_input()
    var direction = global_transform.basis * Vector3(movement_input.x, 0, movement_input.y)
    if direction:
      velocity.x = direction.x
      velocity.z = direction.z
    else:
      velocity.x = move_toward(velocity.x, 0, delta)
      velocity.z = move_toward(velocity.z, 0, delta)

    move_and_slide()

  func _physics_process(delta):
    var is_colliding = _process_on_physical_movement(delta)
    if !is_colliding:
      _process_rotation_on_input(delta)
      _process_movement_on_input(delta)

នៅពេលអ្នកលេងដើរទៅកន្លែងដែលពួកគេមិនគួរទៅ
------------------------------------------

សូមគិតអំពីស្ថានភាពដែលអ្នកលេងនៅខាងក្រៅបន្ទប់ចាក់សោ។
អ្នកមិនចង់ឱ្យអ្នកលេងចូលទៅក្នុងបន្ទប់នោះទេ រហូតដល់ទ្វារត្រូវបានដោះសោ។
អ្នកក៏មិនចង់ឱ្យអ្នកលេងឃើញអ្វីដែលនៅក្នុងបន្ទប់នេះដែរ។

តក្កវិជ្ជាសម្រាប់ផ្លាស់ទីអ្នកលេងតាមរយៈការបញ្ចូលឧបករណ៍បញ្ជាការពាររឿងនេះយ៉ាងល្អ។
អ្នកលេងជួបប្រទះ static body ហើយកូដរារាំងអ្នកលេងកុំឱ្យផ្លាស់ទីចូលទៅក្នុងបន្ទប់។

ទោះជាយ៉ាងណាក៏ដោយ ជាមួយ XR មិនមានអ្វីរារាំងអ្នកលេងពីការបោះជំហានទៅមុខពិតប្រាកដនោះទេ។

ជាមួយនឹងវិធីសាស្ត្រទាំងពីរដែលបានរៀបចំខាងលើ យើងនឹងការពារ character body កុំឱ្យផ្លាស់ទីទៅកន្លែងដែលអ្នកលេងមិនអាចទៅបាន។
ដោយសារអ្នកលេងបានផ្លាស់ទីជាក់ស្តែងទៅទីតាំងនេះ កាមេរ៉ាឥឡូវនេះនឹងផ្លាស់ទីចូលទៅក្នុងបន្ទប់។

ដំណោះស្រាយសមហេតុផលគឺត្រូវរារាំងចលនាទាំងស្រុង
ហើយកែសម្រួលទីតាំងនៃចំណុច XR origin ដើម្បីឱ្យអ្នកលេងស្ថិតនៅខាងក្រៅបន្ទប់។

បញ្ហាជាមួយវិធីសាស្ត្រនេះគឺថាចលនាជាក់ស្តែងឥឡូវនេះមិនត្រូវបានចម្លងនៅក្នុងលំហនិម្មិតទេ។
វានឹងបណ្តាលឱ្យមានអាការៈវិលមុខ ឬចង់ក្អួត (nausea) សម្រាប់អ្នកលេង។

អ្វីដែលហ្គេម XR ជាច្រើនធ្វើជំនួសវិញ គឺវាស់ចម្ងាយរវាងកន្លែងដែលអ្នកលេងស្ថិតនៅជាក់ស្តែង
និងកន្លែងដែលរាងកាយនិម្មិតរបស់អ្នកលេងត្រូវបានទុកចោល។
នៅពេលចម្ងាយនេះកើនឡើង ជាធម្មតាដល់ចម្ងាយពីរបីសង់ទីម៉ែត្រ អេក្រង់នឹងងងឹតបន្តិចម្តងៗ។

ដំណោះស្រាយរបស់យើងខាងលើនឹងអនុញ្ញាតឱ្យយើងបន្ថែមតក្កវិជ្ជានេះទៅក្នុងកូដនៅចុងបញ្ចប់នៃជំហានទី 1។

ការកែលម្អបន្ថែមទៀតចំពោះកូដដែលបានបង្ហាញអាចជា៖

  - ការអនុញ្ញាតឱ្យមានការបញ្ចូលឧបករណ៍បញ្ជាដរាបណាចម្ងាយនេះនៅតូចនៅឡើយ,
  - នៅតែអនុវត្តទំនាញផែនដីទៅលើអ្នកលេង ទោះបីជានៅពេលដែលការបញ្ចូលឧបករណ៍បញ្ជាត្រូវបានបិទក៏ដោយ។

.. note::
  គម្រោងសាកល្បងចលនានៅក្នុងឃ្លាំងគម្រោងសាកល្បងរបស់យើងមានឧទាហរណ៍នៃការធ្វើឱ្យអេក្រង់ងងឹតនៅពេលអ្នកប្រើប្រាស់ដើរចូលទៅក្នុងតំបន់ហាមឃាត់។

ការណែនាំបន្ថែមសម្រាប់ការកែលម្អ
--------------------------------

ចំណុចខាងលើផ្តល់នូវជម្រើសល្អពីរជាចំណុចចាប់ផ្តើមសម្រាប់ការអនុវត្តហ្គេម room scale XR។

រឿងពីរបីទៀតដែលគួរចង្អុលបង្ហាញដែលអ្នកទំនងជាចង់អនុវត្ត៖

  * កម្ពស់នៃកាមេរ៉ាអាចត្រូវបានប្រើដើម្បីរកមើលថាតើអ្នកលេងកំពុងឈរ អង្គុយចុះ លោត ឬដេក។
    អ្នកអាចកែសម្រួលទំហំ និងទិសដៅនៃ collision shape តាមនោះ។
    ពិន្ទុបន្ថែមពិសេសសម្រាប់ការបន្ថែម collision shapes ច្រើនដើម្បីឱ្យក្បាល និងរាងកាយមានរូបរាងផ្ទាល់ខ្លួនដែលមានទំហំត្រឹមត្រូវជាងមុន។
  * នៅពេលឈុតផ្ទុកដំបូង អ្នកលេងអាចស្ថិតនៅឆ្ងាយពីចំណុចកណ្តាលនៃ tracking space។
    វាអាចបណ្តាលឱ្យអ្នកលេងកើតនៅក្នុងបន្ទប់ផ្សេងពីចំណុច origin របស់យើង។
    ហ្គេមឥឡូវនេះនឹងព្យាយាម ហើយបរាជ័យ ក្នុងការផ្លាស់ទីរាងកាយអ្នកលេងពីចំណុចចាប់ផ្តើមទៅកន្លែងដែលអ្នកលេងកំពុងឈរ។
    អ្នកគួរតែអនុវត្តអនុគមន៍កំណត់ឡើងវិញ (reset function) ដែលផ្លាស់ទីចំណុច origin ដើម្បីឱ្យអ្នកលេងស្ថិតនៅក្នុងទីតាំងចាប់ផ្តើមត្រឹមត្រូវ។

ការកែលម្អទាំងពីរខាងលើតម្រូវឱ្យអ្នកលេងត្រៀមខ្លួនរួចរាល់ និងឈរត្រង់ខ្លួន។
មិនមានការធានាទេ ព្រោះអ្នកលេងប្រហែលជានៅតែកំពុងពាក់កាសរបស់ពួកគេនៅឡើយ។

ហ្គេមជាច្រើន រួមទាំង XR Tools ដោះស្រាយបញ្ហានេះដោយណែនាំអេក្រង់ណែនាំ ឬអេក្រង់ផ្ទុកដែលអ្នកលេងត្រូវចុចប៊ូតុងនៅពេលពួកគេរួចរាល់។
បរិយាកាសចាប់ផ្តើមនេះជារឿយៗជាទីតាំងធំមួយដែលទីតាំងរបស់អ្នកលេងមានផលប៉ះពាល់តិចតួចទៅលើអ្វីដែលអ្នកលេងឃើញ។
នៅពេលអ្នកលេងរួចរាល់ ហើយចុចប៊ូតុង នេះគឺជាពេលដែលអ្នកកត់ត្រាទីតាំង និងកម្ពស់នៃកាមេរ៉ា។
