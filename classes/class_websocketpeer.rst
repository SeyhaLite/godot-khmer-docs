:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិពីប្រភពកូដរបស់ Godot engine ។
.. កម្មវិធីបង្កើត៖ https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py ។
.. ប្រភព XML៖ https://github.com/godotengine/godot/tree/master/modules/websocket/doc_classes/WebSocketPeer.xml ។

.. _class_WebSocketPeer:

WebSocketPeer
=============

**បន្តមរតកពី៖** :ref:`PacketPeer<class_PacketPeer>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

ការតភ្ជាប់ WebSocket មួយ។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

ថ្នាក់នេះតំណាងឱ្យការតភ្ជាប់ WebSocket ហើយអាចប្រើជាម៉ាស៊ីនភ្ញៀវ WebSocket (អនុលោមតាម `RFC 6455 <https://datatracker.ietf.org/doc/html/rfc6455>`__) ឬជា remote peer នៃម៉ាស៊ីនមេ WebSocket។

អ្នកអាចផ្ញើស៊ុមគោលពីរ WebSocket (binary frames) ដោយប្រើ :ref:`PacketPeer.put_packet()<class_PacketPeer_method_put_packet>` និងស៊ុមអក្សរ WebSocket (text frames) ដោយប្រើ :ref:`send()<class_WebSocketPeer_method_send>` (គួរប្រើស៊ុមអក្សរនៅពេលធ្វើអន្តរកម្មជាមួយ API ផ្អែកលើអក្សរ)។ អ្នកអាចពិនិត្យមើលប្រភេទស៊ុមនៃកញ្ចប់ទិន្នន័យចុងក្រោយតាមរយៈ :ref:`was_string_packet()<class_WebSocketPeer_method_was_string_packet>`។

ដើម្បីចាប់ផ្តើមម៉ាស៊ីនភ្ញៀវ WebSocket ដំបូងត្រូវហៅ :ref:`connect_to_url()<class_WebSocketPeer_method_connect_to_url>` បន្ទាប់មកហៅ :ref:`poll()<class_WebSocketPeer_method_poll>` ជាទៀងទាត់ (ឧ. អំឡុងពេលដំណើរការ :ref:`Node<class_Node>`)។ អ្នកអាចសួររកស្ថានភាព socket តាមរយៈ :ref:`get_ready_state()<class_WebSocketPeer_method_get_ready_state>` ទទួលបានចំនួនកញ្ចប់ទិន្នន័យដែលកំពុងរង់ចាំដោយប្រើ :ref:`PacketPeer.get_available_packet_count()<class_PacketPeer_method_get_available_packet_count>` និងទាញយកពួកវាតាមរយៈ :ref:`PacketPeer.get_packet()<class_PacketPeer_method_get_packet>`។


.. tabs::

 .. code-tab:: gdscript

    extends Node

    var socket = WebSocketPeer.new()

    func _ready():
        socket.connect_to_url("wss://example.com")

    func _process(delta):
        socket.poll()
        var state = socket.get_ready_state()
        if state == WebSocketPeer.STATE_OPEN:
            while socket.get_available_packet_count():
                print("Packet: ", socket.get_packet())
        elif state == WebSocketPeer.STATE_CLOSING:
            # បន្ត poll ដើម្បីសម្រេចការបិទឱ្យបានត្រឹមត្រូវ។
            pass
        elif state == WebSocketPeer.STATE_CLOSED:
            var code = socket.get_close_code()
            var reason = socket.get_close_reason()
            print("WebSocket closed with code: %d, reason %s. Clean: %s" % [code, reason, code != -1])
            set_process(false) # បញ្ឈប់ការដំណើរការ។



ដើម្បីប្រើ peer ជាផ្នែកមួយនៃម៉ាស៊ីនមេ WebSocket សូមមើល :ref:`accept_stream()<class_WebSocketPeer_method_accept_stream>` និងមេរៀនណែនាំតាមអ៊ីនធឺណិត។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
--------------

.. table::
   :widths: auto

   +---------------------------------------------------+--------------------------------------------------------------------------------+-------------------------+
   | :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`handshake_headers<class_WebSocketPeer_property_handshake_headers>`       | ``PackedStringArray()`` |
   +---------------------------------------------------+--------------------------------------------------------------------------------+-------------------------+
   | :ref:`float<class_float>`                         | :ref:`heartbeat_interval<class_WebSocketPeer_property_heartbeat_interval>`     | ``0.0``                 |
   +---------------------------------------------------+--------------------------------------------------------------------------------+-------------------------+
   | :ref:`int<class_int>`                             | :ref:`inbound_buffer_size<class_WebSocketPeer_property_inbound_buffer_size>`   | ``65535``               |
   +---------------------------------------------------+--------------------------------------------------------------------------------+-------------------------+
   | :ref:`int<class_int>`                             | :ref:`max_queued_packets<class_WebSocketPeer_property_max_queued_packets>`     | ``4096``                |
   +---------------------------------------------------+--------------------------------------------------------------------------------+-------------------------+
   | :ref:`int<class_int>`                             | :ref:`outbound_buffer_size<class_WebSocketPeer_property_outbound_buffer_size>` | ``65535``               |
   +---------------------------------------------------+--------------------------------------------------------------------------------+-------------------------+
   | :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`supported_protocols<class_WebSocketPeer_property_supported_protocols>`   | ``PackedStringArray()`` |
   +---------------------------------------------------+--------------------------------------------------------------------------------+-------------------------+

.. rst-class:: classref-reftable-group

វិធីសាស្ត្រ
-----------

.. table::
   :widths: auto

   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Error<enum_@GlobalScope_Error>`  | :ref:`accept_stream<class_WebSocketPeer_method_accept_stream>`\ (\ stream\: :ref:`StreamPeer<class_StreamPeer>`\ )                                                           |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |void|                                 | :ref:`close<class_WebSocketPeer_method_close>`\ (\ code\: :ref:`int<class_int>` = 1000, reason\: :ref:`String<class_String>` = ""\ )                                         |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Error<enum_@GlobalScope_Error>`  | :ref:`connect_to_url<class_WebSocketPeer_method_connect_to_url>`\ (\ url\: :ref:`String<class_String>`, tls_client_options\: :ref:`TLSOptions<class_TLSOptions>` = null\ )   |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`int<class_int>`                  | :ref:`get_close_code<class_WebSocketPeer_method_get_close_code>`\ (\ ) |const|                                                                                               |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`String<class_String>`            | :ref:`get_close_reason<class_WebSocketPeer_method_get_close_reason>`\ (\ ) |const|                                                                                           |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`String<class_String>`            | :ref:`get_connected_host<class_WebSocketPeer_method_get_connected_host>`\ (\ ) |const|                                                                                       |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`int<class_int>`                  | :ref:`get_connected_port<class_WebSocketPeer_method_get_connected_port>`\ (\ ) |const|                                                                                       |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`int<class_int>`                  | :ref:`get_current_outbound_buffered_amount<class_WebSocketPeer_method_get_current_outbound_buffered_amount>`\ (\ ) |const|                                                   |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`State<enum_WebSocketPeer_State>` | :ref:`get_ready_state<class_WebSocketPeer_method_get_ready_state>`\ (\ ) |const|                                                                                             |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`String<class_String>`            | :ref:`get_requested_url<class_WebSocketPeer_method_get_requested_url>`\ (\ ) |const|                                                                                         |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`String<class_String>`            | :ref:`get_selected_protocol<class_WebSocketPeer_method_get_selected_protocol>`\ (\ ) |const|                                                                                 |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |void|                                 | :ref:`poll<class_WebSocketPeer_method_poll>`\ (\ )                                                                                                                           |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Error<enum_@GlobalScope_Error>`  | :ref:`send<class_WebSocketPeer_method_send>`\ (\ message\: :ref:`PackedByteArray<class_PackedByteArray>`, write_mode\: :ref:`WriteMode<enum_WebSocketPeer_WriteMode>` = 1\ ) |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Error<enum_@GlobalScope_Error>`  | :ref:`send_text<class_WebSocketPeer_method_send_text>`\ (\ message\: :ref:`String<class_String>`\ )                                                                          |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |void|                                 | :ref:`set_no_delay<class_WebSocketPeer_method_set_no_delay>`\ (\ enabled\: :ref:`bool<class_bool>`\ )                                                                        |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>`                | :ref:`was_string_packet<class_WebSocketPeer_method_was_string_packet>`\ (\ ) |const|                                                                                         |
   +----------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ប្រភេទរាប់
----------

.. _enum_WebSocketPeer_WriteMode:

.. rst-class:: classref-enumeration

enum **WriteMode**: :ref:`🔗<enum_WebSocketPeer_WriteMode>`

.. _class_WebSocketPeer_constant_WRITE_MODE_TEXT:

.. rst-class:: classref-enumeration-constant

:ref:`WriteMode<enum_WebSocketPeer_WriteMode>` **WRITE_MODE_TEXT** = ``0``

បញ្ជាក់ថាសារ WebSockets គួរត្រូវបានផ្ទេរជាទិន្នន័យអក្សរ (អនុញ្ញាតតែ UTF-8 ដែលមានសុពលភាពប៉ុណ្ណោះ)។

.. _class_WebSocketPeer_constant_WRITE_MODE_BINARY:

.. rst-class:: classref-enumeration-constant

:ref:`WriteMode<enum_WebSocketPeer_WriteMode>` **WRITE_MODE_BINARY** = ``1``

បញ្ជាក់ថាសារ WebSockets គួរត្រូវបានផ្ទេរជាទិន្នន័យគោលពីរ (អនុញ្ញាតការផ្សំបៃណាមួយក៏បាន)។

.. rst-class:: classref-item-separator

----

.. _enum_WebSocketPeer_State:

.. rst-class:: classref-enumeration

enum **State**: :ref:`🔗<enum_WebSocketPeer_State>`

.. _class_WebSocketPeer_constant_STATE_CONNECTING:

.. rst-class:: classref-enumeration-constant

:ref:`State<enum_WebSocketPeer_State>` **STATE_CONNECTING** = ``0``

Socket ត្រូវបានបង្កើតហើយ។ ការតភ្ជាប់មិនទាន់បើកនៅឡើយទេ។

.. _class_WebSocketPeer_constant_STATE_OPEN:

.. rst-class:: classref-enumeration-constant

:ref:`State<enum_WebSocketPeer_State>` **STATE_OPEN** = ``1``

ការតភ្ជាប់ត្រូវបានបើក ហើយរួចរាល់សម្រាប់ការទំនាក់ទំនង។

.. _class_WebSocketPeer_constant_STATE_CLOSING:

.. rst-class:: classref-enumeration-constant

:ref:`State<enum_WebSocketPeer_State>` **STATE_CLOSING** = ``2``

ការតភ្ជាប់កំពុងស្ថិតក្នុងដំណើរការបិទ។ នេះមានន័យថាសំណើបិទត្រូវបានផ្ញើទៅកាន់ remote peer ប៉ុន្តែមិនទាន់ទទួលបានការបញ្ជាក់នៅឡើយទេ។

.. _class_WebSocketPeer_constant_STATE_CLOSED:

.. rst-class:: classref-enumeration-constant

:ref:`State<enum_WebSocketPeer_State>` **STATE_CLOSED** = ``3``

ការតភ្ជាប់ត្រូវបានបិទ ឬមិនអាចបើកបាន។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_WebSocketPeer_property_handshake_headers:

.. rst-class:: classref-property

:ref:`PackedStringArray<class_PackedStringArray>` **handshake_headers** = ``PackedStringArray()`` :ref:`🔗<class_WebSocketPeer_property_handshake_headers>`

.. rst-class:: classref-property-setget

- |void| **set_handshake_headers**\ (\ value\: :ref:`PackedStringArray<class_PackedStringArray>`\ )
- :ref:`PackedStringArray<class_PackedStringArray>` **get_handshake_headers**\ (\ )

HTTP headers បន្ថែមដែលត្រូវផ្ញើអំឡុងពេល WebSocket handshake។

\ **ចំណាំ៖** មិនត្រូវបានគាំទ្រនៅក្នុងការនាំចេញ Web ដោយសារការរឹតបន្តឹងរបស់កម្មវិធីរុករក។



.. classref_note::

    អារេដែលត្រឡប់មកវិញត្រូវបាន *ចម្លង* ហើយការផ្លាស់ប្តូរណាមួយចំពោះវានឹងមិនធ្វើបច្ចុប្បន្នភាពតម្លៃលក្ខណសម្បត្តិដើមឡើយ។ សូមមើល :ref:`PackedStringArray<class_PackedStringArray>` សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_property_heartbeat_interval:

.. rst-class:: classref-property

:ref:`float<class_float>` **heartbeat_interval** = ``0.0`` :ref:`🔗<class_WebSocketPeer_property_heartbeat_interval>`

.. rst-class:: classref-property-setget

- |void| **set_heartbeat_interval**\ (\ value\: :ref:`float<class_float>`\ )
- :ref:`float<class_float>` **get_heartbeat_interval**\ (\ )

ចន្លោះពេល (គិតជាវិនាទី) ដែល peer នឹងផ្ញើស៊ុមត្រួតពិនិត្យ "ping" របស់ WebSocket ដោយស្វ័យប្រវត្តិ។ នៅពេលកំណត់ទៅជា ``0`` គ្មានស៊ុមត្រួតពិនិត្យ "ping" ណាមួយនឹងត្រូវបានផ្ញើឡើយ។

\ **ចំណាំ៖** គ្មានប្រសិទ្ធភាពនៅក្នុងការនាំចេញ Web ដោយសារការរឹតបន្តឹងរបស់កម្មវិធីរុករក។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_property_inbound_buffer_size:

.. rst-class:: classref-property

:ref:`int<class_int>` **inbound_buffer_size** = ``65535`` :ref:`🔗<class_WebSocketPeer_property_inbound_buffer_size>`

.. rst-class:: classref-property-setget

- |void| **set_inbound_buffer_size**\ (\ value\: :ref:`int<class_int>`\ )
- :ref:`int<class_int>` **get_inbound_buffer_size**\ (\ )

ទំហំនៃ input buffer គិតជាបៃ (ប្រហែលជាចំនួនអង្គចងចាំអតិបរមាដែលនឹងត្រូវបានបម្រុងទុកសម្រាប់កញ្ចប់ទិន្នន័យចូល)។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_property_max_queued_packets:

.. rst-class:: classref-property

:ref:`int<class_int>` **max_queued_packets** = ``4096`` :ref:`🔗<class_WebSocketPeer_property_max_queued_packets>`

.. rst-class:: classref-property-setget

- |void| **set_max_queued_packets**\ (\ value\: :ref:`int<class_int>`\ )
- :ref:`int<class_int>` **get_max_queued_packets**\ (\ )

ចំនួនកញ្ចប់ទិន្នន័យអតិបរមាដែលនឹងត្រូវបានអនុញ្ញាតនៅក្នុងជួររង់ចាំ (ទាំងចូល និងចេញ)។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_property_outbound_buffer_size:

.. rst-class:: classref-property

:ref:`int<class_int>` **outbound_buffer_size** = ``65535`` :ref:`🔗<class_WebSocketPeer_property_outbound_buffer_size>`

.. rst-class:: classref-property-setget

- |void| **set_outbound_buffer_size**\ (\ value\: :ref:`int<class_int>`\ )
- :ref:`int<class_int>` **get_outbound_buffer_size**\ (\ )

ទំហំនៃ input buffer គិតជាបៃ (ប្រហែលជាចំនួនអង្គចងចាំអតិបរមាដែលនឹងត្រូវបានបម្រុងទុកសម្រាប់កញ្ចប់ទិន្នន័យចេញ)។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_property_supported_protocols:

.. rst-class:: classref-property

:ref:`PackedStringArray<class_PackedStringArray>` **supported_protocols** = ``PackedStringArray()`` :ref:`🔗<class_WebSocketPeer_property_supported_protocols>`

.. rst-class:: classref-property-setget

- |void| **set_supported_protocols**\ (\ value\: :ref:`PackedStringArray<class_PackedStringArray>`\ )
- :ref:`PackedStringArray<class_PackedStringArray>` **get_supported_protocols**\ (\ )

ពិធីការរង (sub-protocols) របស់ WebSocket ដែលត្រូវបានអនុញ្ញាតអំឡុងពេល WebSocket handshake។



.. classref_note::

    អារេដែលត្រឡប់មកវិញត្រូវបាន *ចម្លង* ហើយការផ្លាស់ប្តូរណាមួយចំពោះវានឹងមិនធ្វើបច្ចុប្បន្នភាពតម្លៃលក្ខណសម្បត្តិដើមឡើយ។ សូមមើល :ref:`PackedStringArray<class_PackedStringArray>` សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាវិធីសាស្ត្រ
---------------------

.. _class_WebSocketPeer_method_accept_stream:

.. rst-class:: classref-method

:ref:`Error<enum_@GlobalScope_Error>` **accept_stream**\ (\ stream\: :ref:`StreamPeer<class_StreamPeer>`\ ) :ref:`🔗<class_WebSocketPeer_method_accept_stream>`

ទទួលយកការតភ្ជាប់ peer ដែលធ្វើ HTTP handshake ជាម៉ាស៊ីនមេ WebSocket។ ``stream`` ត្រូវតែជា TCP stream ដែលមានសុពលភាពដែលទាញយកតាមរយៈ :ref:`TCPServer.take_connection()<class_TCPServer_method_take_connection>` ឬ TLS stream ដែលបានទទួលយកតាមរយៈ :ref:`StreamPeerTLS.accept_stream()<class_StreamPeerTLS_method_accept_stream>`។

\ **ចំណាំ៖** មិនត្រូវបានគាំទ្រនៅក្នុងការនាំចេញ Web ដោយសារការរឹតបន្តឹងរបស់កម្មវិធីរុករក។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_close:

.. rst-class:: classref-method

|void| **close**\ (\ code\: :ref:`int<class_int>` = 1000, reason\: :ref:`String<class_String>` = ""\ ) :ref:`🔗<class_WebSocketPeer_method_close>`

បិទការតភ្ជាប់ WebSocket នេះ។

\ ``code`` គឺជាកូដស្ថានភាពសម្រាប់ការបិទ (សូមមើល `RFC 6455 section 7.4 <https://datatracker.ietf.org/doc/html/rfc6455#section-7.4.1>`__ សម្រាប់បញ្ជីកូដស្ថានភាពដែលមានសុពលភាព)។ ប្រសិនបើ ``code`` អវិជ្ជមាន ការតភ្ជាប់នឹងត្រូវបានបិទភ្លាមៗដោយមិនជូនដំណឹងដល់ remote peer ឡើយ។

\ ``reason`` គឺជាមូលហេតុដែលមនុស្សអាចអានបានសម្រាប់ការបិទការតភ្ជាប់។ វាអាចជាខ្សែអក្សរ UTF-8 ណាមួយដែលតូចជាង 123 បៃ។

\ **ចំណាំ៖** ដើម្បីសម្រេចបានការបិទដោយស្អាត អ្នកនឹងត្រូវបន្ត poll រហូតដល់ :ref:`STATE_CLOSED<class_WebSocketPeer_constant_STATE_CLOSED>` ត្រូវបានទៅដល់។

\ **ចំណាំ៖** ការនាំចេញ Web ប្រហែលជាមិនគាំទ្រកូដស្ថានភាពទាំងអស់ទេ។ សូមមើលឯកសារជាក់លាក់របស់កម្មវិធីរុករកសម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_connect_to_url:

.. rst-class:: classref-method

:ref:`Error<enum_@GlobalScope_Error>` **connect_to_url**\ (\ url\: :ref:`String<class_String>`, tls_client_options\: :ref:`TLSOptions<class_TLSOptions>` = null\ ) :ref:`🔗<class_WebSocketPeer_method_connect_to_url>`

ភ្ជាប់ទៅកាន់ URL ដែលបានផ្តល់។ វិញ្ញាបនបត្រ TLS នឹងត្រូវបានផ្ទៀងផ្ទាត់ធៀបនឹងឈ្មោះម៉ាស៊ីន (hostname) នៅពេលភ្ជាប់ដោយប្រើពិធីការ ``wss://``។ អ្នកអាចបញ្ជូនប៉ារ៉ាម៉ែត្រស្រេចចិត្ត ``tls_client_options`` ដើម្បីកំណត់អាជ្ញាធរបញ្ជាក់វិញ្ញាបនបត្រដែលទុកចិត្ត (trusted certification authorities) ឬបិទការផ្ទៀងផ្ទាត់ឈ្មោះទូទៅ (common name verification)។ សូមមើល :ref:`TLSOptions.client()<class_TLSOptions_method_client>` និង :ref:`TLSOptions.client_unsafe()<class_TLSOptions_method_client_unsafe>`។

\ **ចំណាំ៖** វិធីសាស្ត្រនេះមិនរាំងស្ទះ (non-blocking) ទេ ហើយនឹងត្រឡប់ :ref:`@GlobalScope.OK<class_@GlobalScope_constant_OK>` មុនពេលការតភ្ជាប់ត្រូវបានបង្កើត ដរាបណាប៉ារ៉ាម៉ែត្រដែលបានផ្តល់មានសុពលភាព ហើយ peer មិនស្ថិតក្នុងស្ថានភាពមិនត្រឹមត្រូវ (ឧ. បានភ្ជាប់រួចហើយ)។ ត្រូវហៅ :ref:`poll()<class_WebSocketPeer_method_poll>` ជាទៀងទាត់ (ឧ. អំឡុងពេលដំណើរការ :ref:`Node<class_Node>`) ហើយពិនិត្យលទ្ធផលនៃ :ref:`get_ready_state()<class_WebSocketPeer_method_get_ready_state>` ដើម្បីដឹងថាតើការតភ្ជាប់ជោគជ័យឬបរាជ័យ។

\ **ចំណាំ៖** ដើម្បីជៀសវាងការព្រមាន ឬកំហុស mixed content នៅក្នុង Web អ្នកប្រហែលជាត្រូវប្រើ ``url`` ដែលចាប់ផ្តើមដោយ ``wss://`` (សុវត្ថិភាព) ជំនួសឱ្យ ``ws://``។ នៅពេលធ្វើដូច្នេះ សូមប្រាកដថាអ្នកប្រើឈ្មោះដែនពេញលេញ (fully qualified domain name) ដែលត្រូវគ្នានឹងឈ្មោះដែលបានកំណត់ក្នុងវិញ្ញាបនបត្រ TLS របស់ម៉ាស៊ីនមេ។ កុំភ្ជាប់ដោយផ្ទាល់តាមរយៈអាសយដ្ឋាន IP សម្រាប់ការតភ្ជាប់ ``wss://`` ព្រោះវានឹងមិនត្រូវគ្នានឹងវិញ្ញាបនបត្រ TLS ឡើយ។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_get_close_code:

.. rst-class:: classref-method

:ref:`int<class_int>` **get_close_code**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_get_close_code>`

ត្រឡប់កូដស្ថានភាពស៊ុមបិទ WebSocket ដែលបានទទួល ឬ ``-1`` នៅពេលការតភ្ជាប់មិនត្រូវបានបិទដោយស្អាត។ ហៅវិធីសាស្ត្រនេះតែនៅពេលដែល :ref:`get_ready_state()<class_WebSocketPeer_method_get_ready_state>` ត្រឡប់ :ref:`STATE_CLOSED<class_WebSocketPeer_constant_STATE_CLOSED>` ប៉ុណ្ណោះ។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_get_close_reason:

.. rst-class:: classref-method

:ref:`String<class_String>` **get_close_reason**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_get_close_reason>`

ត្រឡប់ខ្សែអក្សរមូលហេតុស្ថានភាពស៊ុមបិទ WebSocket ដែលបានទទួល។ ហៅវិធីសាស្ត្រនេះតែនៅពេលដែល :ref:`get_ready_state()<class_WebSocketPeer_method_get_ready_state>` ត្រឡប់ :ref:`STATE_CLOSED<class_WebSocketPeer_constant_STATE_CLOSED>` ប៉ុណ្ណោះ។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_get_connected_host:

.. rst-class:: classref-method

:ref:`String<class_String>` **get_connected_host**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_get_connected_host>`

ត្រឡប់អាសយដ្ឋាន IP នៃ peer ដែលបានភ្ជាប់។

\ **ចំណាំ៖** មិនមាននៅក្នុងការនាំចេញ Web ឡើយ។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_get_connected_port:

.. rst-class:: classref-method

:ref:`int<class_int>` **get_connected_port**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_get_connected_port>`

ត្រឡប់ច្រកពីចម្ងាយ (remote port) នៃ peer ដែលបានភ្ជាប់។

\ **ចំណាំ៖** មិនមាននៅក្នុងការនាំចេញ Web ឡើយ។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_get_current_outbound_buffered_amount:

.. rst-class:: classref-method

:ref:`int<class_int>` **get_current_outbound_buffered_amount**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_get_current_outbound_buffered_amount>`

ត្រឡប់បរិមាណទិន្នន័យបច្ចុប្បន្ននៅក្នុង outbound websocket buffer។ **ចំណាំ៖** ការនាំចេញ Web ប្រើ WebSocket.bufferedAmount ខណៈដែលវេទិកាផ្សេងទៀតប្រើ buffer ខាងក្នុង។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_get_ready_state:

.. rst-class:: classref-method

:ref:`State<enum_WebSocketPeer_State>` **get_ready_state**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_get_ready_state>`

ត្រឡប់ស្ថានភាពរួចរាល់ (ready state) នៃការតភ្ជាប់។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_get_requested_url:

.. rst-class:: classref-method

:ref:`String<class_String>` **get_requested_url**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_get_requested_url>`

ត្រឡប់ URL ដែលបានស្នើសុំដោយ peer នេះ។ URL ត្រូវបានទាញយកពី ``url`` ដែលបានបញ្ជូនទៅកាន់ :ref:`connect_to_url()<class_WebSocketPeer_method_connect_to_url>` ឬពី HTTP headers នៅពេលដើរតួជាម៉ាស៊ីនមេ (ពោលគឺនៅពេលប្រើ :ref:`accept_stream()<class_WebSocketPeer_method_accept_stream>`)។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_get_selected_protocol:

.. rst-class:: classref-method

:ref:`String<class_String>` **get_selected_protocol**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_get_selected_protocol>`

ត្រឡប់ពិធីការរង (sub-protocol) WebSocket ដែលបានជ្រើសរើសសម្រាប់ការតភ្ជាប់នេះ ឬខ្សែអក្សរទទេ ប្រសិនបើពិធីការរងមិនទាន់ត្រូវបានជ្រើសរើសនៅឡើយ។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_poll:

.. rst-class:: classref-method

|void| **poll**\ (\ ) :ref:`🔗<class_WebSocketPeer_method_poll>`

ធ្វើបច្ចុប្បន្នភាពស្ថានភាពការតភ្ជាប់ និងទទួលកញ្ចប់ទិន្នន័យចូល។ ហៅអនុគមន៍នេះជាទៀងទាត់ ដើម្បីរក្សាវាឱ្យស្ថិតក្នុងស្ថានភាពស្អាត។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_send:

.. rst-class:: classref-method

:ref:`Error<enum_@GlobalScope_Error>` **send**\ (\ message\: :ref:`PackedByteArray<class_PackedByteArray>`, write_mode\: :ref:`WriteMode<enum_WebSocketPeer_WriteMode>` = 1\ ) :ref:`🔗<class_WebSocketPeer_method_send>`

ផ្ញើ ``message`` ដែលបានផ្តល់ដោយប្រើ ``write_mode`` ដែលចង់បាន។ នៅពេលផ្ញើ :ref:`String<class_String>` គួរប្រើ :ref:`send_text()<class_WebSocketPeer_method_send_text>`។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_send_text:

.. rst-class:: classref-method

:ref:`Error<enum_@GlobalScope_Error>` **send_text**\ (\ message\: :ref:`String<class_String>`\ ) :ref:`🔗<class_WebSocketPeer_method_send_text>`

ផ្ញើ ``message`` ដែលបានផ្តល់ដោយប្រើម៉ូដអក្សរ (text mode) របស់ WebSocket។ គួរប្រើវិធីសាស្ត្រនេះជាង :ref:`PacketPeer.put_packet()<class_PacketPeer_method_put_packet>` នៅពេលធ្វើអន្តរកម្មជាមួយ API ភាគីទីបីដែលផ្អែកលើអក្សរ (ឧ. នៅពេលប្រើសារទ្រង់ទ្រាយ :ref:`JSON<class_JSON>`)។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_set_no_delay:

.. rst-class:: classref-method

|void| **set_no_delay**\ (\ enabled\: :ref:`bool<class_bool>`\ ) :ref:`🔗<class_WebSocketPeer_method_set_no_delay>`

បិទក្បួនដោះស្រាយ Nagle (Nagle's algorithm) នៅលើ TCP socket មូលដ្ឋាន (លំនាំដើម)។ សូមមើល :ref:`StreamPeerTCP.set_no_delay()<class_StreamPeerTCP_method_set_no_delay>` សម្រាប់ព័ត៌មានបន្ថែម។

\ **ចំណាំ៖** មិនមាននៅក្នុងការនាំចេញ Web ឡើយ។

.. rst-class:: classref-item-separator

----

.. _class_WebSocketPeer_method_was_string_packet:

.. rst-class:: classref-method

:ref:`bool<class_bool>` **was_string_packet**\ (\ ) |const| :ref:`🔗<class_WebSocketPeer_method_was_string_packet>`

ត្រឡប់ ``true`` ប្រសិនបើកញ្ចប់ទិន្នន័យដែលបានទទួលចុងក្រោយត្រូវបានផ្ញើជាទិន្នន័យអក្សរ។ សូមមើល :ref:`WriteMode<enum_WebSocketPeer_WriteMode>`។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរត្រូវបានបដិសេធ (override) ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះត្រូវបានទាមទារឱ្យបដិសេធ (override) នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់ក្រៅទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួនអាគុយម៉ង់បន្ថែមណាមួយបន្ទាប់ពីអាគុយម៉ង់ដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យមួយ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីប្រមាណវិធីត្រឹមត្រូវសម្រាប់ប្រើជាមួយប្រភេទទិន្នន័យនេះជាអង្គប្រមាណវិធីខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ជាតិ (flags) ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
