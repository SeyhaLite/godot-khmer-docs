.. _doc_cross-compiling_for_ios_on_linux:

ការចងក្រងឆ្លងប្រព័ន្ធសម្រាប់ iOS នៅលើ Linux
===========================================

.. highlight:: shell

នីតិវិធីសម្រាប់កិច្ចការនេះមានភាពស្មុគស្មាញបន្តិច ហើយទាមទារជំហានជាច្រើន
ប៉ុន្តែនៅពេលដែលអ្នកបានកំណត់រចនាសម្ព័ន្ធបរិស្ថានបានត្រឹមត្រូវហើយ អ្នកអាច
ចងក្រង Godot សម្រាប់ iOS នៅពេលណាក៏បានតាមដែលអ្នកចង់។

សេចក្តីប្រកាសបដិសេធ
--------------------

ខណៈពេលដែលវាអាចទៅរួចក្នុងការចងក្រងសម្រាប់ iOS នៅលើបរិស្ថាន Linux ក៏ដោយ Apple
មានការរឹតត្បិតយ៉ាងខ្លាំងចំពោះឧបករណ៍ដែលត្រូវប្រើ (ជាពិសេសផ្នែករឹង)
ដោយអនុញ្ញាតឱ្យប្រើប្រាស់ស្ទើរតែផលិតផលរបស់ពួកគេតែប៉ុណ្ណោះសម្រាប់ការអភិវឌ្ឍ។ ដូច្នេះ
វិធីនេះ **មិនមែនជាវិធីផ្លូវការទេ**។ ទោះជាយ៉ាងណាក៏ដោយ ក្នុងឆ្នាំ 2010 Apple បាននិយាយថាពួកគេបានបន្ធូរបន្ថយ
`គោលការណ៍ណែនាំពិនិត្យ App Store <https://developer.apple.com/app-store/review/guidelines/>`__ មួយចំនួន
ដើម្បីអនុញ្ញាតឱ្យប្រើឧបករណ៍ណាមួយក៏បាន ដរាបណាឯកសារ binary លទ្ធផលមិន
ទាញយកកូដណាមួយ ដែលមានន័យថាវាគួរតែអាចប្រើប្រាស់នីតិវិធី
ដែលបានរៀបរាប់នៅទីនេះ និងការចងក្រងឆ្លងប្រព័ន្ធសម្រាប់ binary បាន។

តម្រូវការ
---------

- `XCode ជាមួយ iOS SDK <https://developer.apple.com/download/all/?q=Xcode>`__
  (អ្នកត្រូវតែចូលគណនី Apple ID ដើម្បីទាញយក Xcode)។
- `Clang >= 3.5 <https://clang.llvm.org>`__ សម្រាប់ម៉ាស៊ីនអភិវឌ្ឍន៍របស់អ្នក
  ដែលបានដំឡើង និងស្ថិតនៅក្នុង ``PATH``។ វាត្រូវតែជាកំណែ >= 3.5
  ដើម្បីកំណត់គោលដៅស្ថាបត្យកម្ម ``arm64``។
- `xar <https://mackyle.github.io/xar/>`__ និង `pbzx <https://github.com/NiklasRosenstein/pbzx>`__
  (តម្រូវឱ្យមានដើម្បីពន្លាបណ្ណសារ ``.xip`` ដែល Xcode ភ្ជាប់មកជាមួយ)។

  - សម្រាប់ការបង្កើត xar និង pbzx អ្នកប្រហែលជាចង់អនុវត្តតាម
    `មគ្គុទ្ទេសក៍នេះ <https://gist.github.com/phracker/1944ce190e01963c550566b749bd2b54>`__។

- `cctools-port <https://github.com/tpoechtrager/cctools-port>`__
  សម្រាប់ឧបករណ៍បង្កើតដែលត្រូវការ។ នីតិវិធីសម្រាប់ការបង្កើតមានលក្ខណៈពិសេសបន្តិច
  ហើយត្រូវបានរៀបរាប់ដូចខាងក្រោម។

  - វាក៏មានភាពអាស្រ័យបន្ថែមមួយចំនួនទៀតផងដែរ៖ automake, autogen, libtool។

ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន
-----------------------------

ការរៀបចំ SDK
~~~~~~~~~~~~

ពន្លាឯកសារ Xcode ``.xip`` ដែលអ្នកបានទាញយកពីគេហទំព័រអ្នកអភិវឌ្ឍន៍របស់ Apple៖

::

    mkdir xcode
    xar -xf /path/to/Xcode_X.x.xip -C xcode
    pbzx -n Content | cpio -i

    [...]
    ######### Blocks

សូមចំណាំថា សម្រាប់ពាក្យបញ្ជាខាងក្រោម អ្នកនឹងត្រូវជំនួសកំណែ (``x.x``)
ជាមួយនឹងកំណែ iOS SDK ណាមួយដែលអ្នកកំពុងប្រើ។ ប្រសិនបើអ្នកមិនស្គាល់កំណែ iPhone SDK
របស់អ្នកទេ អ្នកអាចមើលឯកសារ JSON នៅខាងក្នុង
``Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs``។

ពន្លាយក iOS SDK៖

::

    export IOS_SDK_VERSION="x.x"
    mkdir -p iPhoneSDK/iPhoneOS${IOS_SDK_VERSION}.sdk
    cp -r xcode/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS.sdk/* iPhoneSDK/iPhoneOS${IOS_SDK_VERSION}.sdk
    cp -r xcode/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/include/c++/* iPhoneSDK/iPhoneOS${IOS_SDK_VERSION}.sdk/usr/include/c++
    fusermount -u xcode

វេចខ្ចប់ SDK ដើម្បីឱ្យ cctools អាចប្រើប្រាស់វាបាន៖

::

    cd iPhoneSDK
    tar -cf - * | xz -9 -c - > iPhoneOS${IOS_SDK_VERSION}.sdk.tar.xz

ឈុតឧបករណ៍ (Toolchain)
~~~~~~~~~~~~~~~~~~~~~~~

បង្កើត cctools៖

::

    git clone https://github.com/tpoechtrager/cctools-port.git
    cd cctools-port/usage_examples/ios_toolchain
    ./build.sh /path/iPhoneOS${IOS_SDK_VERSION}.sdk.tar.xz arm64

ចម្លងឧបករណ៍ទាំងនោះទៅកាន់ទីតាំងដែលមានរបៀបរៀបរយ។ សូមចំណាំថា ស្គ្រីប SCons សម្រាប់
ការបង្កើតនឹងស្វែងរកនៅក្រោម ``usr/bin`` នៅខាងក្នុងថតឯកសារដែលអ្នកផ្តល់ឱ្យ
សម្រាប់ toolchain binaries ដូច្នេះអ្នកត្រូវតែចម្លងទៅកាន់ថតរងបែបនេះ ស្រដៀងនឹង
ពាក្យបញ្ជាខាងក្រោម៖

::

    mkdir -p "$HOME/iostoolchain/usr"
    cp -r target/bin "$HOME/iostoolchain/usr/"

ឥឡូវនេះ អ្នកគួរតែមាន iOS toolchain binaries នៅក្នុង
``$HOME/iostoolchain/usr/bin``។

ការចងក្រង Godot សម្រាប់ iPhone
------------------------------

នៅពេលដែលអ្នកបានអនុវត្តជំហានខាងលើរួចហើយ អ្នកគួរតែរក្សាទុករបស់ពីរយ៉ាងនៅក្នុង
បរិស្ថានរបស់អ្នក៖ toolchain ដែលបានបង្កើត និងថតឯកសារ iPhoneOS SDK។ របស់ទាំងនោះ
អាចស្ថិតនៅទីណាក៏បានតាមដែលអ្នកចង់ ព្រោះអ្នកត្រូវផ្តល់ទីតាំងរបស់ពួកវាទៅឱ្យ
ពាក្យបញ្ជាបង្កើត SCons។

ដើម្បីឱ្យប្រព័ន្ធ iPhone ត្រូវបានរកឃើញ អ្នកត្រូវកំណត់អថេរបរិស្ថាន ``OSXCROSS_IOS``
ទៅជាតម្លៃអ្វីក៏បាន។

::

    export OSXCROSS_IOS="anything"

ឥឡូវនេះ អ្នកអាចចងក្រងសម្រាប់ iPhone ដោយប្រើ SCons តាមវិធីស្តង់ដាររបស់ Godot
ជាមួយនឹងអាគុយម៉ង់បន្ថែមមួយចំនួនដើម្បីផ្តល់ទីតាំងត្រឹមត្រូវ៖

::

    scons platform=ios arch=arm64 target=template_release IOS_SDK_PATH="/path/to/iPhoneSDK" IOS_TOOLCHAIN_PATH="/path/to/iostoolchain" ios_triple="arm-apple-darwin11-"
