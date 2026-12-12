.. _doc_xr_full_screen_effects:

បែបផែនពេញអេក្រង់ XR (XR full screen effects)
===============================================

នៅពេលបន្ថែមបែបផែនពេញអេក្រង់ផ្ទាល់ខ្លួនទៅក្នុងកម្មវិធី XR របស់អ្នក វិធីសាស្ត្រមួយគឺ
ការប្រើផ្ទៃរាងចតុកោណពេញអេក្រង់ (full screen quad) និងអនុវត្តបែបផែនទៅលើ shader របស់ quad នោះ។
បន្ថែមណូដ :ref:`MeshInstance3D <class_MeshInstance3D>`
ទៅក្នុងឈុត (scene) របស់អ្នកជាកូនរបស់ :ref:`XRCamera3D <class_XRCamera3D>`
ហើយកំណត់លក្ខណៈសម្បត្តិ ``mesh`` ទៅជា :ref:`QuadMesh <class_QuadMesh>`។
កំណត់ទទឹង និងកម្ពស់របស់ quad ទៅជា ``2``។

.. image:: img/xr_full_screen_effects_starting_quad.webp

បន្ទាប់មកអ្នកអាចបន្ថែម shader ទៅ quad របស់អ្នកដើម្បីឱ្យវាគ្របដណ្តប់អេក្រង់។ នេះត្រូវបានធ្វើដោយកំណត់
``POSITION`` ដែលភ្ជាប់មកជាមួយរបស់ vertex shader ទៅជា ``vec4(VERTEX.xy, 1.0, 1.0)``។
ទោះជាយ៉ាងណាក៏ដោយ នៅពេលបង្កើតបែបផែនដែលស្ថិតនៅចំកណ្តាលខាងមុខទិដ្ឋភាពរបស់អ្នកប្រើប្រាស់
(ដូចជាបែបផែន vignette) លទ្ធផលចុងក្រោយអាចមើលទៅមិនត្រឹមត្រូវនៅក្នុង XR ទេ។

ខាងក្រោមនេះបង្ហាញរូបភាពថតពីទិដ្ឋភាពភ្នែកស្តាំជាមួយ vignette shader ទាំងពីកាស និងពី render target ផ្ទាល់។
រូបភាពខាងឆ្វេងគឺជា shader ដែលមិនបានកែប្រែ; រូបភាពខាងស្តាំកែសម្រួល full screen quad ដោយប្រើ projection matrix។
ខណៈពេលដែលរូបភាពខាងឆ្វេងស្ថិតនៅចំកណ្តាលក្នុង render target វាបែរជាឃ្លាតពីកណ្តាលនៅក្នុងទិដ្ឋភាពកាស។
ប៉ុន្តែ បន្ទាប់ពីអនុវត្ត projection matrix យើងឃើញថាបែបផែនត្រូវបានតម្រឹមចំកណ្តាលនៅក្នុងកាសផ្ទាល់។

.. image:: img/xr_full_screen_effects_vignette_before_after.webp

ការអនុវត្ត projection matrix
-----------------------------

ដើម្បីតម្រឹមបែបផែនឱ្យចំកណ្តាលបានត្រឹមត្រូវ ``POSITION`` នៃ full screen quad
ត្រូវគិតគូរពីមុំមើលមិនស៊ីមេទ្រី (asymmetric field of view)។ ដើម្បីធ្វើដូចនេះ ខណៈពេលដែលធានាថា quad
គ្របដណ្តប់ពេញ render target ទាំងមូល យើងអាចបែងចែក quad (subdivide) ហើយអនុវត្ត projection matrix
ទៅលើ inner vertices។ សូមបង្កើន subdivide width និង depth របស់ quad។

.. image:: img/xr_full_screen_effects_ending_quad.webp

បន្ទាប់មក នៅក្នុងអនុគមន៍ vertex នៃ shader របស់យើង យើងអនុវត្ត offset ពី projection matrix ទៅលើ
inner vertices។ នេះជាឧទាហរណ៍អំពីរបៀបដែលអ្នកអាចធ្វើដូចនេះជាមួយ vignette shader សាមញ្ញខាងលើ៖

.. code-block:: glsl

  shader_type spatial;
  render_mode depth_test_disabled, skip_vertex_transform, unshaded, cull_disabled;

  // Modify VERTEX.xy using the projection matrix to correctly center the effect.
  void vertex() {
	  vec2 vert_pos = VERTEX.xy;

	  if (length(vert_pos) < 0.99) {
		  vec4 offset = PROJECTION_MATRIX * vec4(0.0, 0.0, 1.0, 1.0);
		  vert_pos += (offset.xy / offset.w);
	  }

	  POSITION = vec4(vert_pos, 1.0, 1.0);
  }

  void fragment() {
	  ALBEDO = vec3(0.0);
	  ALPHA = dot(UV * 2.0 - 1.0, UV * 2.0 - 1.0) * 2.0;
  }


.. note:: សម្រាប់ព័ត៌មានបន្ថែមអំពី asymmetric FOV និងគោលបំណងរបស់វា សូមមើល
          `Meta Asymmetric Field of View FAQ <https://developers.meta.com/horizon/documentation/unity/unity-asymmetric-fov-faq/>`_ នេះ។

ដែនកំណត់
---------

វិធីសាស្ត្របែបផែនពេញអេក្រង់នេះមិនមានបញ្ហាប្រសិទ្ធភាពសម្រាប់បែបផែន per-pixel ដូចជា vignette shader ខាងលើទេ។
ទោះជាយ៉ាងណាក៏ដោយ មិនត្រូវបានណែនាំឱ្យអានពី screen texture នៅពេលប្រើបច្ចេកទេសនេះឡើយ។
បែបផែនពេញអេក្រង់ដែលតម្រូវឱ្យអានពី screen texture នឹងបិទការបង្កើនប្រសិទ្ធភាព rendering ទាំងអស់នៅក្នុង XR។
នេះគឺដោយសារតែនៅពេលអានពី screen texture Godot ធ្វើការចម្លង render buffer ទាំងមូល;
វាបង្កើនបន្ទុកការងារយ៉ាងខ្លាំងសម្រាប់ GPU និងអាចបង្កើតបញ្ហាប្រសិទ្ធភាព។
