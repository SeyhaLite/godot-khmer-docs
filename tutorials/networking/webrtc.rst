:article_outdated: True

.. _doc_webrtc:

WebRTC
======

HTML5, WebSocket, WebRTC
------------------------

លក្ខណៈពិសេសដ៏អស្ចារ្យមួយរបស់ Godot គឺសមត្ថភាពរបស់វាក្នុងការ export ទៅកាន់វេទិកា HTML5/WebAssembly ដែលអនុញ្ញាតឱ្យហ្គេមរបស់អ្នកដំណើរការដោយផ្ទាល់នៅក្នុងកម្មវិធីរុករកតាមអ៊ីនធឺណិតនៅពេលអ្នកប្រើប្រាស់ចូលមើលគេហទំព័ររបស់អ្នក។

នេះគឺជាឱកាសដ៏ល្អសម្រាប់ទាំងគម្រោងសាកល្បង (demos) និងហ្គេមពេញលេញ ប៉ុន្តែវាធ្លាប់មានដែនកំណត់មួយចំនួន។ នៅក្នុងផ្នែកបណ្តាញ កម្មវិធីរុករកតាមអ៊ីនធឺណិតធ្លាប់គាំទ្រតែ HTTPRequests ប៉ុណ្ណោះរហូតដល់ពេលថ្មីៗនេះ នៅពេលដែល WebSocket និងបន្ទាប់មក WebRTC ត្រូវបានស្នើឡើងជាស្តង់ដារ។

WebSocket
~~~~~~~~~

នៅពេលពិធីការ WebSocket ត្រូវបានធ្វើឱ្យមានស្តង់ដារនៅក្នុងខែធ្នូ ឆ្នាំ 2011 វាបានអនុញ្ញាតឱ្យកម្មវិធីរុករកតាមអ៊ីនធឺណិតបង្កើតការតភ្ជាប់ដែលមានស្ថេរភាព និងទ្វេទិសទៅកាន់ WebSocket server។ ពិធីការនេះគឺជាឧបករណ៍ដ៏មានអានុភាពខ្លាំងដើម្បីផ្ញើការជូនដំណឹងជំរុញ (push notifications) ទៅកាន់កម្មវិធីរុករកតាមអ៊ីនធឺណិត ហើយត្រូវបានប្រើដើម្បីអនុវត្តកម្មវិធីជជែក ហ្គេមប្តូរវេន។ល។

ទោះជាយ៉ាងណាក៏ដោយ WebSockets នៅតែប្រើការតភ្ជាប់ TCP ដែលល្អសម្រាប់ភាពជឿជាក់ ប៉ុន្តែមិនល្អសម្រាប់ latency ទេ ដូច្នេះមិនល្អសម្រាប់កម្មវិធីពេលវេលាជាក់ស្តែងដូចជា VoIP និងហ្គេមដែលមានល្បឿនលឿនឡើយ។

WebRTC
~~~~~~

ដោយហេតុផលនេះ ចាប់តាំងពីឆ្នាំ 2010 មក Google បានចាប់ផ្តើមធ្វើការលើបច្ចេកវិទ្យាថ្មីមួយឈ្មោះថា WebRTC ដែលក្រោយមកនៅឆ្នាំ 2017 បានក្លាយជា W3C candidate recommendation។ WebRTC គឺជាសំណុំនៃលក្ខណៈបច្ចេកទេសដែលស្មុគស្មាញជាងមុនច្រើន ហើយពឹងផ្អែកលើបច្ចេកវិទ្យាជាច្រើនទៀតនៅពីក្រោយឆាក (ICE, DTLS, SDP) ដើម្បីផ្តល់នូវការទំនាក់ទំនងលឿន ពេលវេលាជាក់ស្តែង និងមានសុវត្ថិភាពរវាង peers ពីរ។

គំនិតនេះគឺដើម្បីស្វែងរកផ្លូវលឿនបំផុតរវាង peers ទាំងពីរ ហើយបង្កើតការទំនាក់ទំនងដោយផ្ទាល់នៅពេលណាដែលអាចធ្វើទៅបាន (ពោលគឺព្យាយាមជៀសវាង relaying server)។

ទោះជាយ៉ាងណាក៏ដោយ នេះភ្ជាប់មកជាមួយលក្ខខណ្ឌមួយ គឺថាព័ត៌មានមេឌៀមួយចំនួនត្រូវតែផ្លាស់ប្តូររវាង peers ទាំងពីរ មុនពេលការទំនាក់ទំនងអាចចាប់ផ្តើម (ក្នុងទម្រង់ជាខ្សែអក្សរ Session Description Protocol - SDP)។ ជាធម្មតា នេះធ្វើឡើងតាមរយៈអ្វីដែលហៅថា WebRTC Signaling Server។

.. image:: img/webrtc_signaling.png

Peers ភ្ជាប់ទៅកាន់ signaling server (ឧទាហរណ៍ WebSocket server) ហើយផ្ញើព័ត៌មានមេឌៀរបស់ពួកគេ។ បន្ទាប់មក server បញ្ជូនព័ត៌មាននេះបន្តទៅ peers ផ្សេងទៀត ដែលអនុញ្ញាតឱ្យពួកគេបង្កើតការទំនាក់ទំនងដោយផ្ទាល់ដែលចង់បាន។ នៅពេលជំហាននេះត្រូវបានបញ្ចប់ peers អាចផ្តាច់ចេញពី signaling server ហើយរក្សាការតភ្ជាប់ Peer-to-Peer (P2P) ដោយផ្ទាល់ឱ្យបើកជានិច្ច។

ការប្រើប្រាស់ WebRTC នៅក្នុង Godot
----------------------------------

WebRTC ត្រូវបានអនុវត្តនៅក្នុង Godot តាមរយៈថ្នាក់សំខាន់ពីរគឺ :ref:`WebRTCPeerConnection <class_WebRTCPeerConnection>` និង :ref:`WebRTCDataChannel <class_WebRTCDataChannel>` បូករួមទាំងការអនុវត្ត multiplayer API គឺ :ref:`WebRTCMultiplayerPeer <class_WebRTCMultiplayerPeer>`។ សូមមើលផ្នែកស្តីពី :ref:`high-level multiplayer <doc_high_level_multiplayer>` សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

.. note:: ថ្នាក់ទាំងនេះមានផ្តល់ជូនដោយស្វ័យប្រវត្តិនៅក្នុង HTML5 ប៉ុន្តែ **តម្រូវឱ្យមាន plugin GDExtension ខាងក្រៅនៅលើវេទិកា native (មិនមែន HTML5)**។ សូមពិនិត្យមើល `ឃ្លាំងកូដ plugin webrtc-native <https://github.com/godotengine/webrtc-native>`__ សម្រាប់ការណែនាំ និងដើម្បីទទួលបាន `ការចេញផ្សាយចុងក្រោយបំផុត <https://github.com/godotengine/webrtc-native/releases>`__។

.. warning::

    នៅពេល export ទៅកាន់ Android ត្រូវប្រាកដថាបានបើកសិទ្ធិ ``INTERNET``
    នៅក្នុង Android export preset មុនពេល export គម្រោង ឬ
    ប្រើប្រាស់ one-click deploy។ បើមិនដូច្នោះទេ ការទំនាក់ទំនងបណ្តាញគ្រប់ប្រភេទនឹងត្រូវបាន
    រារាំងដោយ Android។

ឧទាហរណ៍ការតភ្ជាប់អប្បបរមា
~~~~~~~~~~~~~~~~~~~~~~~~~

ឧទាហរណ៍នេះនឹងបង្ហាញអ្នកពីរបៀបបង្កើតការតភ្ជាប់ WebRTC រវាង peers ពីរនៅក្នុងកម្មវិធីតែមួយ។
នេះមិនសូវមានប្រយោជន៍ទេក្នុងជីវិតពិត ប៉ុន្តែវានឹងផ្តល់ឱ្យអ្នកនូវទិដ្ឋភាពទូទៅដ៏ល្អអំពីរបៀបដែលការតភ្ជាប់ WebRTC ត្រូវបានរៀបចំ។

::

    extends Node

    # Create the two peers
    var p1 = WebRTCPeerConnection.new()
    var p2 = WebRTCPeerConnection.new()
    # And a negotiated channel for each each peer
    var ch1 = p1.create_data_channel("chat", {"id": 1, "negotiated": true})
    var ch2 = p2.create_data_channel("chat", {"id": 1, "negotiated": true})

    func _ready():
        # Connect P1 session created to itself to set local description.
        p1.session_description_created.connect(p1.set_local_description)
        # Connect P1 session and ICE created to p2 set remote description and candidates.
        p1.session_description_created.connect(p2.set_remote_description)
        p1.ice_candidate_created.connect(p2.add_ice_candidate)

        # Same for P2
        p2.session_description_created.connect(p2.set_local_description)
        p2.session_description_created.connect(p1.set_remote_description)
        p2.ice_candidate_created.connect(p1.add_ice_candidate)

        # Let P1 create the offer
        p1.create_offer()

        # Wait a second and send message from P1.
        await get_tree().create_timer(1).timeout
        ch1.put_packet("Hi from P1".to_utf8_buffer())

        # Wait a second and send message from P2.
        await get_tree().create_timer(1).timeout
        ch2.put_packet("Hi from P2".to_utf8_buffer())

    func _process(_delta):
        # Poll connections
        p1.poll()
        p2.poll()

        # Check for messages
        if ch1.get_ready_state() == ch1.STATE_OPEN and ch1.get_available_packet_count() > 0:
            print("P1 received: ", ch1.get_packet().get_string_from_utf8())
        if ch2.get_ready_state() == ch2.STATE_OPEN and ch2.get_available_packet_count() > 0:
            print("P2 received: ", ch2.get_packet().get_string_from_utf8())

នេះនឹងបោះពុម្ព៖

::

    P1 received: Hi from P1
    P2 received: Hi from P2

ឧទាហរណ៍ signaling ក្នុងមូលដ្ឋាន (Local signaling)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ឧទាហរណ៍នេះពង្រីកបន្ថែមលើឧទាហរណ៍មុន ដោយបំបែក peers ទៅជាឈុត (scenes) ពីរផ្សេងគ្នា និងប្រើប្រាស់ :ref:`singleton <doc_singletons_autoload>` ជា signaling server។

::

    extends Node
    # An example p2p chat client.

    var peer = WebRTCPeerConnection.new()

    # Create negotiated data channel.
    var channel = peer.create_data_channel("chat", {"negotiated": true, "id": 1})

    func _ready():
        # Connect all functions.
        peer.ice_candidate_created.connect(self._on_ice_candidate)
        peer.session_description_created.connect(self._on_session)

        # Register to the local signaling server (see below for the implementation).
        Signaling.register(String(get_path()))


    func _on_ice_candidate(mid, index, sdp):
        # Send the ICE candidate to the other peer via signaling server.
        Signaling.send_candidate(String(get_path()), mid, index, sdp)


    func _on_session(type, sdp):
        # Send the session to other peer via signaling server.
        Signaling.send_session(String(get_path()), type, sdp)
        # Set generated description as local.
        peer.set_local_description(type, sdp)


    func _process(delta):
        # Always poll the connection frequently.
        peer.poll()
        if channel.get_ready_state() == WebRTCDataChannel.STATE_OPEN:
            while channel.get_available_packet_count() > 0:
                print(String(get_path()), " received: ", channel.get_packet().get_string_from_utf8())


    func send_message(message):
        channel.put_packet(message.to_utf8_buffer())

ហើយឥឡូវនេះសម្រាប់ local signaling server៖

.. note:: local signaling server នេះត្រូវបានបម្រុងទុកឱ្យប្រើជា :ref:`singleton <doc_singletons_autoload>` ដើម្បីភ្ជាប់ peers ពីរនៅក្នុងឈុតតែមួយ។

::

    # A local signaling server. Add this to autoloads with name "Signaling" (/root/Signaling)
    extends Node

    # We will store the two peers here
    var peers = []

    func register(path):
        assert(peers.size() < 2)
        peers.append(path)
        if peers.size() == 2:
            get_node(peers[0]).peer.create_offer()


    func _find_other(path):
        # Find the other registered peer.
        for p in peers:
            if p != path:
                return p
        return ""


    func send_session(path, type, sdp):
        var other = _find_other(path)
        assert(other != "")
        get_node(other).peer.set_remote_description(type, sdp)


    func send_candidate(path, mid, index, sdp):
        var other = _find_other(path)
        assert(other != "")
        get_node(other).peer.add_ice_candidate(mid, index, sdp)

បន្ទាប់មកអ្នកអាចប្រើវាដូចនេះ៖

::

    # Main scene (main.gd)
    extends Node

    const Chat = preload("res://chat.gd")

    func _ready():
        var p1 = Chat.new()
        var p2 = Chat.new()
        add_child(p1)
        add_child(p2)

        # Wait a second and send message from P1
        await get_tree().create_timer(1).timeout
        p1.send_message("Hi from %s" % String(p1.get_path()))

        # Wait a second and send message from P2
        await get_tree().create_timer(1).timeout
        p2.send_message("Hi from %s" % String(p2.get_path()))

នេះនឹងបោះពុម្ពអ្វីដែលស្រដៀងទៅនឹងនេះ៖

::

    /root/main/@@3 received: Hi from /root/main/@@2
    /root/main/@@2 received: Hi from /root/main/@@3

Remote signaling ជាមួយ WebSocket
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

គម្រោងសាកល្បងកម្រិតខ្ពស់ជាងនេះដែលប្រើ WebSocket សម្រាប់ធ្វើ signaling peers និង :ref:`WebRTCMultiplayerPeer <class_WebRTCMultiplayerPeer>` មាននៅក្នុង `គម្រោងសាកល្បង godot <https://github.com/godotengine/godot-demo-projects>`_ នៅក្រោម ``networking/webrtc_signaling``។
