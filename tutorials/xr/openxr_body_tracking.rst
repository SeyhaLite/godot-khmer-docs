.. _doc_openxr_body_tracking:

ការតាមដានរាងកាយ OpenXR (OpenXR body tracking)
===============================================

ការគាំទ្រសម្រាប់ការតាមដានរាងកាយពេញលេញនៅក្នុង OpenXR ទើបតែចាប់ផ្តើមមានសម្រាប់វេទិកាមួយចំនួនតូចប៉ុណ្ណោះ។
នៅពេលដែលការគាំទ្រមានស្ថិរភាពជាងមុន ព័ត៌មាននឹងត្រូវបានបន្ថែមទៅក្នុងទំព័រនេះ។

ការគាំទ្រ HTC Tracker
---------------------

ជម្រើសមួយដែលមានរយៈពេលយូរមកហើយ គឺការតាមដានរាងកាយពេញលេញដោយប្រើ HTC trackers។
បច្ចុប្បន្នពួកវាត្រូវបានគាំទ្រតាមរយៈ SteamVR និងនៅលើកាស HTC Elite XR។
ពួកវាត្រូវបានបង្ហាញតាមរយៈប្រព័ន្ធ action map។

ឧបករណ៍តាមដានទាំងនេះត្រូវបានកំណត់អត្តសញ្ញាណដោយតួនាទី (roles) របស់ពួកវាដែលត្រូវបានកំណត់ឱ្យនៅពេលកំណត់រចនាសម្ព័ន្ធ។
គ្រាន់តែបន្ថែមណូដ :ref:`XRController3D <class_xrcontroller3d>` ជាកូនរបស់
ណូដ :ref:`XROrigin3D <class_xrorigin3d>` ហើយកំណត់ឧបករណ៍តាមដានមួយក្នុងចំណោមឧបករណ៍តាមដានខាងក្រោម៖

.. list-table:: ឧបករណ៍តាមដាន HTC
  :widths: 100
  :header-rows: 0

  * - /user/vive_tracker_htcx/role/handheld_object
  * - /user/vive_tracker_htcx/role/left_foot
  * - /user/vive_tracker_htcx/role/right_foot
  * - /user/vive_tracker_htcx/role/left_shoulder
  * - /user/vive_tracker_htcx/role/right_shoulder
  * - /user/vive_tracker_htcx/role/left_elbow
  * - /user/vive_tracker_htcx/role/right_elbow
  * - /user/vive_tracker_htcx/role/left_knee
  * - /user/vive_tracker_htcx/role/right_knee
  * - /user/vive_tracker_htcx/role/waist
  * - /user/vive_tracker_htcx/role/chest
  * - /user/vive_tracker_htcx/role/camera
  * - /user/vive_tracker_htcx/role/keyboard

ឥឡូវនេះអ្នកអាចប្រើឧបករណ៍ទាំងនេះជាគោលដៅសម្រាប់ IK modifiers នៅលើរូបតំណាងរាងកាយពេញលេញ (full body avatar)។
