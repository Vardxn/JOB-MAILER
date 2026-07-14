import os

TARGET_EMAILS = [
    "sakc3112@gmail.com", "aparna.khanna@paytm.com", "itsme88meera@gmail.com",
    "girish.srao@tcs.com", "anita.agrawal@morganstanley.com", "uday.shaw@xperi.com",
    "gaurav.agarwal@walmart.com", "pratik.chaudhari@oportun.com", "megha.valsan@uplight.com",
    "tanupriya.jsr7@gmail.com", "sampa_hr@yahoo.co.in", "ruchira.gupta@teamcomputers.com",
    "devops@click-labs.com", "rabins@bajajcapital.com", "jyothika.lobo@greenpeace.org",
    "sangita.chatterjee@bigbasket.com", "agadre@tibco.com", "valerie.gruber@paytm.com",
    "parul.sohu@snapdeal.com", "pankhuri.juyal@absolutdata.com", "srikanth.nagarajan@olacabs.com",
    "ravi.gupta@dainikbhaskar.com", "shaleen.madan@lodhagroup.com", "lesley.mcculley@learningmate.com",
    "reemagarg@smcindiaonline.com", "ajay.duragkar@bilt.com", "monika.dhuli@teamlease.com",
    "sucharita@blackbuck.com", "monika@freshdesk.com", "remya@policybazaar.com",
    "shikhad@itm.edu", "thomasrb@google.com", "amol.shirodkar@keva.co.in",
    "santosh.singh@lumaxmail.com", "abhishek_bhunjia@whirlpool.com", "monika.yadav@accenture.com",
    "meetika.malhotra@nearbuy.com", "devashri.wechalekar@tatatechnologies.com", "arunanand@fullcontact.com",
    "gaurav.patel@allieddigital.net", "kanupriya.manchanda@infobeans.com", "sharmila.khan@ca.com",
    "anoop@gratitudeindia.com", "pushpendra.sigh@yahoo.com", "hrd.nagpur@pridehotel.com",
    "parulpathak@ltfs.com", "jgeorge@broadcom.com", "manish.chum@whirlpoolcorp.com",
    "subhajit@jetking.com", "babu@indeed.com", "r.venkatanarayanan@rane.co.in",
    "vinod.connections@a1technology.com", "wasim.khan@sulawines.com", "kishan.jadaun@zomato.com",
    "sreeranganath.iv@aircel.co.in", "vibhu.dewan@nielsen.com", "vandana.wadhwa@optiontown.com",
    "yogesh.se@cleartax.in", "aditi@dream11.com", "kannan@naturalremedy.com",
    "ajaybhuta@unimarkremedies.com", "shilpamalhotra@urbanclap.com", "neha.nanda@rrd.com",
    "nasopa@tower-research.com", "amit@screen-magic.com", "garima@posist.com",
    "gayatri.kunjithaya@citrix.com", "isha.mahajan@girnarsoft.com", "kumar.ram@sanmina.com",
    "melissa@jigsawacademy.com", "mohammed.siddique@capillarytech.com", "niraj.srivastava@dayalgroup.com",
    "nirmala.maheshwari@yashco.com", "pavan@medicalnaukri.com", "reenaz@gttconnect.com",
    "sonal.chaudhary@tothenew.com", "mohan.a@position2.com", "nkhan@webuy.com",
    "sweta.singh@kelltontech.com", "anandkn@mobiusservices.com", "balaji.j@clovetech.com",
    "girish.kohli@proptiger.com", "priyadarshini.gangurde@goair.in", "vani@fundsindia.com",
    "pashmina.chawla@expertvillagemedia.com", "kshitij_kashyap@uhc.com", "ltemburi@otsi-usa.com",
    "gauri.agarwal@crestechglobal.com", "jegan@cogzidel.com", "pooja.tripathi@bluestone.com",
    "shamita.ghosh@bookmyshow.com", "tarun.tyagi@axtria.com", "komal.arora@metacube.com",
    "preeti-negi@unicharm.com", "sajivincent@mm.co.in", "amit@vserv.com",
    "mohnish.makode@yash.com", "rashmi@byjus.com", "rcs@arista.com",
    "sapna@furlenco.com", "srikanth@plivo.com", "sudhakar.gummaraju@shahi.co.in",
    "paul.dsouza@kirloskar-electric.com", "smandani@letsalign.com", "asha.nair@ironmountain.com",
    "mahima.agarwal@darcl.com", "niraj.gaur@jalindia.co.in", "syed.faizan@rsrit.com",
    "shiv@dtdc.com", "marketing@greenlightplanet.com", "debojyoti.dutta@bhandariautomobile.com",
    "smudem@inkriti.com", "gunjan.a@solutionsinfini.com", "hnair@aurusinc.com",
    "janhavi@lushlife.co.in", "jeff.schlade@lakewoodcityschools.org", "karthikeyan@sheenlac.in",
    "madhuri@webaroo.com", "pujya@zendrive.com", "ramyadav@kiratplastics.com",
    "reshma.mohan@regalbeloit.com", "chandu@gensolinc.com", "satish.d@gvmfl.com",
    "shilpa.singh@annexlogics.com", "shuchi@thesachdevgroup.com", "shyam.g@sparctechnologies.com",
    "suhasini.k@dragarwal.com", "sdubey@jindalsteel.com", "swayamprajna@ajatus.in",
    "tulika.agrawal@sgei.org", "venugopal@confianzit.com", "vinod.malik@a1technology.biz",
    "hr@shankarmoulding.com", "manisha.sharma@webisdom.com", "manjari.relan@b2r.in",
    "manu.kaushik@magicsw.com", "priti@doselect.com", "saikat.g@aimetr.com",
    "saurabh.pachauri@email.jugnoo.in", "smishra@ivp.in", "vicky.aryan@premhenna.com",
    "vikas.luthra@in.g4s.com", "urja@urjaglobal.in", "amit@simform.com",
    "akatchhi@gulbrandsen.com", "kalpita.sanap@focalworks.in", "kamal.kant@mindmillsoftware.com",
    "mohinder@devalt.org", "neha.jha@halodoc.com", "pratishtha@cfccarriers.com",
    "shambhavi@paisabazaar.com", "hr@sghshospitals.com", "srishti.wadhwa@logicladder.com",
    "ael@achiieversequitiesltd.com", "amlan.si@ghspl.com", "asingh@microsoft.com",
    "catherine.zheng@haier.net", "gurudutt@getl.in", "hema@perfinthealthcare.com",
    "jenny@tatvic.com", "jinu@m2comsys.com", "tech@lgwltd.com",
    "paul@istarindia.com", "rajeev.nair@lifecarehll.com", "shirin@jugnoo.in",
    "yamuna@sunnetwork.in", "aaliabegum@cetpainfotech.com", "akrushi.das@careernet.co.in",
    "amitbrahmbhatt@webmyne.com", "amrender.singh@bindalpapers.com", "anjali@codefire.in",
    "anshita.rajput@1mg.com", "anuradha.welfode@paytronicindia.com", "apsar.shaikh@abakinfotech.com",
    "ashok@hrmantra.com", "avishek@meghdoottextiles.com", "bhushan.lion@kirloskar.com",
    "bijesh@soltex.in", "bismita.nayak@lavyaassociates.com", "deepika@ncuindia.edu",
    "divya.akhouri@radiantindustries.in", "gunjan@jobline.in", "jasintha.mary@gyanmatrix.com",
    "jjayasankar@twitter.com", "jhansy.erra@veda.com.au", "meenaxi@vinatiorganics.com",
    "mugdha@mortgageworld.in", "neeraj.bhadouria@easternmills.com", "neha@cimage.in",
    "prajakta.nair@dcc.co.in", "praveenkumar@ceruleaninfotech.com", "rrasal@himedialabs.com",
    "r_shivaram@tritonvalves.com", "renu@eazyerp.com", "ruchi@transneuron.com",
    "rupali@dakshinfo.com", "sahil@zhservices.com", "sd.yadav@metrogroup.co.in",
    "shivhari@maxmunus.com", "sneha.gor@menariniapac.com", "sonal.tomar@snssystem.com",
    "sonam.pandya@vc-erp.com", "tanvi.srivastava@bhartirealty.com", "swathi@hairline.in",
    "swetha@krify.co", "anil.kumar@flytxt.com", "vaibhav.kharya@timesinternet.in",
    "astrid.dcoutho@airliquide.com", "disha.aundhakar@pathcom.com", "ntaneja@schandgroup.com",
    "nishad.sawant@portescap.com", "satyasikha@qualicomindia.com", "seema@wolkensoftware.com",
    "sheshadri.pandey@bridgesgi.com", "mahendra@rungta.ac.in", "zaitun_khan@mouthshut.com",
    "aakansha@multimetals.in", "aditi.dharmadhikari@qualitykiosk.com", "balaguru@aparajitha.com",
    "beas@selectcabs.com", "casie.lord@realart.com", "deepa@watertoday.org",
    "geetika@cairnmartin.com", "gunjan.bairolia@zibanka.com", "ishita@heady.io",
    "jyoti.thakur@sdnainfotech.com", "kiran.dahiya@renewbuy.com", "smagesh@vanenburgsoftware.com",
    "sagar.mahajan@primaryio.com", "mamatamudnoor@auropower.in", "monalee.swapnabh@wk.com",
    "nauman@healthifyme.com", "rachna@sibinfotech.com", "l.kaanthan@olympus.co.in",
    "sahana.pai@nuhospitals.com", "sanjay@dsquarelabs.com", "sharmila@soujanya.com",
    "samreen@ciphercloud.com", "shiv.thakur@phenompeople.com", "shweta.lakhanpal@rjcorp.in",
    "soumyarupa.b@aqbsolutions.com", "s.roy@texmaco.in", "supriya@transasiaadvisors.com",
    "sushmita.das@acquia.com", "travel.technology@travelcentrictechnology.com", "trilok@nestcraft.com",
    "aali.srivastava@decathlon.com", "ashokpriyadarshi@alkem.com", "chakrapani.sharma@fabindia.net",
    "mamta@codal.com", "djacob@ecgroup-intl.com", "gunmeet.kaur@sourcefuse.com",
    "harleen@elensoft.com", "kiran.jadhav@tcognition.com", "krishna@lsnsoft.com",
    "lavina.m@tekplay.com", "maneesha.singh@heckyl.com", "mansidua@dooncompany.com",
    "sandeep.dinesh@artoflivinghr.com", "saritha@primevp.in", "shweta.khare@fieldez.com",
    "suchita.sharma@grofers.com", "swetha@krify.net", "vartika.pandey@jumio.com",
    "vinita.garg@shrirampistons.com", "naveen1.sharma@heromotocorp.com", "ameeta@malakaspice.com",
    "anilgirigoswami@innovativeengineers.co.in", "anish@codeatech.com", "ankita@makeadiff.in",
    "bhavana.unercut@gvkbio.com", "divya.nair@evlg.com", "harpreet.kaur@jbidigital.co.uk",
    "hr@hopscotch.in", "jagpreetm@dreamsol.biz", "mohd@archelons.com",
    "nisha.dudeja@triune.co.in", "nisha@makanis.com", "nishigandha@mangoholidays.in",
    "paresh@ttssolutionsusa.com", "ragav@tabtor.com", "santosh@aarviencon.com",
    "sathya@edutel.in", "shikha@izap.in", "sibi.mathew@rippleslearning.com",
    "sita.thomas@rubyseven.net", "sumita@latikaroy.org", "smalla@mangalamdrugs.com",
    "vardhini.mani@agile-ft.com", "veena@bodhi-pro.com", "vijay@flexituff.com",
    "vishakha@aumcap.com", "ashish.s@grandviewresearch.com", "birva@redolentech.com",
    "alpesh.kothiya@drcsystems.com", "ganesh@growthstory.in", "max.dsouza@menarini.com",
    "raghu.venkatesan@tvs.in", "rashmme@mediaiqdigital.com", "shradha.nair@aptushealth.com",
    "linkedin@suares.in", "apandey@rapidbizapps.com", "gautami@sigmacorpsolutions.com",
    "mkavitha@sourcetrace.com", "kasyap.k@starpowerz.com", "richa.kesarwani@larenon.com",
    "smahajan@cognitivescale.com", "aakanksha@sparktg.com", "allengers.hrd@allengers.net",
    "akshatha.g@manthan.com", "ankur.nayyar@yesbank.in", "darshana.kangokar@igrenenergi.com",
    "charu@dbwebsolutions.com", "debalina.chatterjee@teks.co.in", "devendra.sharma@sael.co",
    "kishor.telang@wotr.org.in", "mandakini@victorsport.in", "raydon@browntape.com",
    "richa.ranjan@moneyview.in", "shalini.dwivedi@ebizontek.com", "sharmila@finadvantage.co.in",
    "sheraz.chaudhry@tkxel.com", "silky@elegantmicroweb.com", "sbethapudi@sorokasoft.com",
    "swapnil.pawnikar@academy-cats.com", "swati.chaudhary@aecdsl.co", "trapti.vajpai@bigsteptech.com",
    "akanksha.mishra@peoplematters.in", "akshaya@rusanpharma.com", "caroline.thomas@biostadt.com",
    "cthakor@idexcorp.com", "nishant.singh@vmock.com", "lana.dopaishi@qliktag.com",
    "blatha@roljobs.com", "vineetha@cbazaar.com", "saurabh@koovs.com",
    "rishi.choudhary@shriramgi.com", "amit.joshi@agrostar.in", "samantha@capdigisoft.com",
    "kpaul@logitech.com", "neha@bold.com", "sasha@full.io",
    "sreeji.pitale@raweng.com", "vishal@brandprovoke.com", "achal.khanna@shrm.org",
    "a.rathore@thesynapses.com", "archana.singh@mojonetworks.com", "arfath@informationevolution.com",
    "chitbhanu@yourstory.com", "dipthir@dckap.com", "girish.pandrangi@highradius.com",
    "gunalan@ampi.in", "himani.puri@itq.in", "hr@kratee.com",
    "parth@quizizz.com", "meenakshi.chauhan@busy.in", "meghna@rajcons.com",
    "murty@intellisofttech.com", "prakasam@kaaviansys.com", "nita.barman@appface.in",
    "nivedan.singh@mintergraph.com", "prabhakar@rubyhall.com", "prithvee@notionpress.com",
    "renuka@intericsdesigns.com", "roshni.bansod@krishnabeads.com", "smallaram@raminfo.com",
    "sanjukta@glionconsulting.com", "seena@designdesk.in", "shameema@isquaresys.com",
    "sumeet.kaur@3pillarglobal.com", "suren@egrovesys.com", "sweta@coppermobile.com",
    "ujwala@shopsocially.com", "veena@overseasinternational.com", "veronica@ochre-media.com",
    "amrita.das@averydennison.com", "ahammed@elementzonline.com", "amruta.umaley@crbtech.in",
    "annett.macgowan@onedirect.in", "anusha.korikoppa@nsinfotech.com", "ashish.semwal@pinelabs.com",
    "farah.rahman@netfunda.com", "gagandeep.singh@vtnetzwelt.com", "henna@sudhamrit.com",
    "hchovatia@gracenote.com", "hpchopra@thapar.edu", "hr@vistarooms.com",
    "jagadish@outshiny.com", "hrd@suseegroup.com", "linu@gjepcindia.com",
    "madhup.agrawal@indiamart.com", "mousumi_hazarika@emedlife.in", "nmaheshwari@fcsltd.com",
    "yogita@leptonsoftware.com", "parkhihukku@digby-morgan.com", "peter.trinidad@dbtech.in",
    "rahul.prakash@advancedmobile.in", "raja.m@voonik.com", "rajesh@brihaspathi.com",
    "raju.bammidi@smscountry.com", "rani@sigmoidanalytics.com", "renuu@planetc.net",
    "info@spiceconnexion.com", "rosy.dash@aabsys.com", "varun.joshi@searce.com",
    "shalu.sood@sterlite.com", "shubhra@wildnettechnologies.com", "rashmi.singha@mgrm.com",
    "smita@bjain.com", "sneha@9to9soft.com", "sreelatha@customerxps.com",
    "swati.sengupta@wlci.in", "vaibhav.zarkar@zimlab.in", "vivek.gharat@jsmcorp.in",
    "yogita.h@digivationworld.com", "arnabi.ghosh@cordlifeindia.com", "babini@hummingbirdindia.com",
    "keerthana@entropyindia.com", "mrigakshi.sarmah@1000island.in", "namratha@technome.co",
    "neha.tiwari@excelind.com", "paramita@niccoventures.com", "payal@iksula.com",
    "pooja@clerisysolutions.com", "pooja@ileadfarmers.com", "shilpa.m@sarvodayaventures.com",
    "shirin@jobsinaspire.com", "shweta.g@kiesquare.com", "simanti@naginteriors.com",
    "sudhanshu@phoenixinfomedia.in", "sudhendu.gadhave@alittleworld.com", "sushil@kljindia.com",
    "vaishali@gandharoil.com", "vilas@hiraprint.in", "dyadav1@batchmaster.com",
    "dhruv.ponkiya@360technosoft.com", "gauri@kisan.net", "schoi@rdgolf.com",
    "tjacob@trueinfluence.com", "ajaysinh.vaghela@infibeam.com", "ankita.s@avankia.com",
    "anvesh.chunduri@dhruva.com", "aravind@gallegasoft.com", "balaji.thiyagarajan@thirdware.com",
    "neeta@porteck.com", "prakash.medicherla@pennywisesolutions.com", "priyanka@manunited.co.in",
    "sanjay.tc@ictkerala.org", "seemab@hackerearth.com", "vijayalakshmi.s@payoda.com",
    "varun@wbcomdesigns.com", "chinmoyee@capitalnumbers.com", "dparekh@officebeacon.com",
    "eeti.patel@mhfcindia.com", "jannat.singh@vlccwellness.com", "kenneth.wheeler@loginextsolutions.com",
    "manali.dalvi@germin8.com", "manoj.chhablani@gate6.com", "mohini.palchowdhury@quantiphi.com",
    "pradeep.saini@roadrunnr.in", "rjain@mindrootstechnologies.com", "shefali.mohapatra@acttv.in",
    "sujoy.guha@jaibalajigroup.com", "vdevaraj@vtiger.com", "rishabh.joshi@nucleussoftware.com",
    "abhyudaya@home.llc", "praveen@fancraze.com", "namra.shaikh@nielseniq.com",
    "affanuddin.m@darwinbox.io", "shakshy.seth@celigo.com", "maanav.doshi@pocketfm.com",
    "pranali.shimpi@avegenhealth.com", "sanyam.jain@sprinklr.com", "pratik.chaudhari@dripcapital.com",
    "saket.kishore@ukg.com", "dsharma@flyhomes.com", "priyanka.agarwal@alteryx.com",
    "raghavendra.jayanti@refinitiv.com", "chidambaram.arunachalam@infor.com", "karpagam.velayutham@surveysparrow.com",
    "aadesh@infinityfincorp.com", "abhishek.singh@linnk.com", "ajain2@expediagroup.com",
    "nishant.kariya@fidelityinternational.com", "sshaikh@phreesia.com", "tushar.poddar@freshworks.com",
    "akanksha.tripathi@bms.com", "vinay.kumar@automationanywhere.com", "priya.trigunayat@hexahealth.com",
    "agarg@tfholdingsinc.com", "mzaman@countrydelight.in", "kaushik.jana@angelbroking.com",
    "sairam@changejar.in", "smit.shahpatel@morningstar.com", "prashant.pohare@synechron.com",
    "poonam.yadav@cba.com.au", "vikas.lund@nasdaq.com", "abhishek.shekhawat@franklintempleton.com",
    "ashutosh.behera@tide.co", "sachin.gupta@mahindra.com", "appaja.koli@axisfinance.in",
    "abhishek.jha@epifi.com", "sarvesh@altre.co.in", "deepak.chawla1@magicbricks.com",
    "diksha.pandey@iopex.com", "shreeyash@namasys.co", "akriti.thakur@fairmoney.io",
    "pavan.cs@narvar.com", "arpit.malhotra@equifax.com", "anmol.hans@marketsandmarkets.com",
    "hemant.kumar@hotstar.com", "ravikiran@appsconsultants.com", "poorvi.sharma@onixnet.com",
    "ypatil@ibaset.com", "jradhakrishnan@athenahealth.com", "manoj.gilada@bnymellon.com",
    "masood.a@media.net", "prashant.ravi@dyson.com", "dinesh@makemytrip.com",
    "tshah@industrialinfo.com", "swati.gupta@optum.com", "bhavana_sharma@ajg.com",
    "rahul.ghuge@icicibank.com", "ashudikshit@applieddatafinance.com", "sandeepn@sundaramalternates.com",
    "aditya@sgx.com", "neeraj.singh@vituscare.com", "amit.chowdhary@herofincorp.com",
    "saurabh.yadav@clickpost.ai", "shrikanta@futurismtechnologies.com", "sneha.singh@okta.com",
    "aarti.kumari@clear.in", "gurjeet@blendfinance.com", "ishaan.rajiv@dbdigital.in",
    "ankita@thehive.ai", "prakash.thakur@avanacompanies.com", "geethan@peoplexcd.com",
    "roy.harsh@bcg.com", "raghul.manikandan@belstar.in", "yash.garg@ipventures.in",
    "hardeepsinghkalra@hsbc.co.in", "manu@poshmark.com", "salman.mirza@taskus.com",
    "ravi@vahan.co", "ruchika.jaithliya@castandcrew.com", "soundarya.g@illuminei.com",
    "anupam.jain@branch.co", "vinod.gurnani@sc.com", "nilesh.sharma@netcracker.com",
    "tejas.ayyar@nomura.com", "suyash_shukla@barry-callebaut.com", "shreyas.n@happiestminds.com",
    "atul.kumar@trafigura.com", "anmol.harjai@smartenergywater.in", "santhosh.rao@cnhind.com",
    "sunil.moharana@moengage.com", "siri.kaliparambil@perfios.com", "kajal.singh@onfido.com",
    "bhavesh.mehta@brightmoney.co", "adesai@atlassian.com", "ankit.jha@delta.com",
    "heena.lalwani@manipalcigna.com", "basanagowda.patil@target.com", "shubham@theninehertz.com",
    "rahul.kumar@authentix.com", "vinay@cuemath.com", "mayank.tayal@newgen.co.in",
    "akumar@dr.instawork.com", "yashish.dua@postman.com", "amol.kelkar@servicenow.com",
    "vigneshk@zenoti.com", "stuti.chugh@technologyadvice.com", "rahul.kawle@cubic.com",
    "umang.pandya@generalmills.com", "nikhil.d@inmed.ai", "jash.j@greyorange.com",
    "manisha.kumari@northerntool.com", "abhinav.singh@zerodha.com", "vijay.anand@talentneuron.com",
    "amit.bhalla@hogarth.com", "yogesh.channa@kaff.in", "saurebh@wagely.app",
    "smriti.bhagat@gartner.com", "mohan.krishna@nobroker.in", "krishna.mendi@honeywell.com",
    "suraj.patil@zscaler.com", "girish.amanapu@conduent.com", "prakhar.maheshwari@lindex.com",
    "vivek.kaushik@mottmac.com", "akash@paysecure.net", "ashwin@mokobara.com",
    "prakhark@leegality.com", "hnagpal@metlife.com", "shoaib.mohammed@dazn.com",
    "uttam.kumar@ecolab.com", "jatin@salarybox.in", "ppathak@cendyn.com",
    "nitin.ranka@allcargologistics.com", "surbhi.sharma@e-arc.com", "niagr@kkwindsolutions.com",
    "varsha.ahirwar@zaggle.in", "ashish_joshi@mccormick.com", "abhishek.kumar@hy-vee.com",
    "deepak.singh@fisglobal.com", "mohithk@cloudninecare.com", "nishant.ranjan@stryker.com",
    "saurabh.r@purplle.com", "david.raj@cognizant.com", "nikhil.chaudhari@bp.com",
    "ajain7@slb.com", "shalini.singh@appsforbharat.com", "priyanka.seriwala@thoughtfocus.com",
    "vinod.sharma@tristhaglobal.com", "shubham.kant@aretove.com", "priyanka.joshi@xplortechnologies.com",
    "debojyoti.roy@mspsteel.com", "vijaydeep.upadhyay@silvertouch.com", "pallavi.patil@majesco.com",
    "rohit.maheshwari@diageo.com", "mani.sharma@allica.bank", "arnav.malviya@syngenta.com",
    "saloni.jain@punchh.com", "gopikrishnang@sulekha.com", "ravindar.mishra@autodesk.com",
    "mansi.sajeja@sbimf.com", "anuj.maurya@paymeindia.in", "tanya.gupta@tagbin.in",
    "gaurav.s@wazirx.com", "bimaljeet.singh@kukufm.com", "ishan_jain@cargill.com",
    "sandeep.hirnaik@eversana.com", "debdoot.mukherjee@meesho.com", "mohammadshabbir.taibani@tomtom.com",
    "reyess@airborn.com", "amitgupta@lambdatest.com", "sachin.t@kreditbee.in",
    "rahul.mahadik@stonex.com", "navneet.kaur@kapturecrm.com", "santosh.rajguru@poonawallafincorp.com",
    "satyam.kumar@chakr.in", "sharma.sumit@salesforce.com", "rohit.nagi@biotique.com",
    "bala@besanttechnologies.com", "vinay.bangartale@gera.in", "ashish.pathak@blinkhealth.com",
    "parth.patelba@hyperlinkinfosystem.com", "asnehi@funfirst.in", "sudarshan.shidore@tcs.com",
    "sawanta@triconenergy.com", "rmishra@visa.com", "tanmay@swiggy.in",
    "kriti.doneria@decisionpoint.in", "kushal.singh@ncr.com", "tmaiti@coursera.org",
    "aditi.bhola@annalect.com", "lyadav@aistrike.com", "surender.sharma@fidelity.com",
    "anuja.saini@aidash.com", "sumesh@instaastro.in", "kaustubh@cubikey.com",
    "priyanshu.tuli@fourkites.com", "tiwari.dipak@principal.com", "nilesh.kumar@solulever.com",
    "saurabh.daptardar@dataeaze.io", "prakash.chenga@tvsmotor.com", "yash.khivasara2@ab-inbev.com",
    "divya.garg@uber.com", "sravana.pisupati@lowes.com", "kalpesh.jajoo@skyflow.com",
    "joydeep.bhowmik@saama.com", "lalit.vyas@lenskart.in", "sukanya.choudhury@uk.tesco.com",
    "ashutosh.d@sunmobility.com", "madankumar.s@bluerose-tech.com", "rakesh.kumar@snowflake.com",
    "tushar.gupta@transunion.com", "santosh.kamble@datasutram.com", "sejuti.sengupta@signify.com",
    "vibhendra.singh@mobilisights.com", "spatade@digite.com", "prajakta.bhosale@mirraw.com",
    "sravan.voona@wenergysoftware.com", "bhavana.martha@amplifyanalytix.com", "soham.dutta@redhat.com",
    "yogesh.bhilare@ubisoft.com", "bajeesh.t@algonomy.com", "abhishek.jha@carelon.com",
    "kunal.k@exactspace.co", "adhole@qualys.com", "shipra.rai@flipkart.com",
    "krunal.chalakh@teganalytics.com", "akalavar@gsuite.cisco.com", "prashant@spendkey.co.uk",
    "harsha.varma@mediassist.in", "kapil.rathore@kcc.com", "kishan.panchal@ardentisys.com",
    "babitha.sanimaina@tesco.com", "gsolomon@ra.rockwell.com", "abhay.bhadani@mobileum.com",
    "udhar@corcentric.com", "soham@vahak.in", "aravind.anugula@project44.com",
    "hirdesh.khanna@hdfcbank.com", "jayashree.patil@tavant.com", "srivastava@adobe.com",
    "vinay.gollapudi@lseg.com", "bpurohit@ocrolus.com", "ajit.jadhav@enveyo.com",
    "kundan.kumar@cashfree.com", "arun.pandey@lendingkart.com", "vinod.k@isocrates.com",
    "satyajit.dash@takeda.com", "dhirajkumar.utage@polestarglobal.com", "vishal.kumar@bharatpe.com",
    "p.bhosale@planetsmartcity.com", "tarun.kumar@mindera.com", "ankit.kumar@netomi.com",
    "shreyas.dharanesh@neuron7.ai", "abhiram@aipalette.com", "kumari_mohini@lilly.com",
    "rajashree.roy@otis.com", "jimmy.lamba@workday.com", "avishek.ghosh@sap.com",
    "pranay@getpowerplay.in", "vivek@reap.global", "laveena.hadkar@jsw.in",
    "shesha@supple.ai", "maitreya.sharma@mindbodyonline.com", "rahul.sarkar@exlservice.com",
    "sharath@wego.com", "kiranawari@sutlejtextiles.com", "tanmay.patni@staycity.com",
    "harshul.dhamu@siemens.com", "mahesh.pol@fractal.ai", "himanshu.sharma@velocity.money",
    "ashok.kumar@tmbi.com", "sherin.thomas@aviso.com", "kapil.rangwani@jci.com",
    "sourav.agasti@unilever.com", "rohit@sprouts.ai", "venkata.ramireddy@go-yubi.com",
    "apeksha.samarth@trent-tata.com", "pankaj.shegokar@michelin.com", "rdiggi@alpha-sense.org",
    "rajat.banne@zageno.com", "shashank.goel@allianz.com", "deepak_pant@epam.com",
    "vartika.vijay@creditsaison-in.com", "vishal.marje@tvarit.com", "manoj.acharya@shell.com",
    "dheeraj.arora@united.com", "ashish.t@pwc.com", "vineesha@aampe.com",
    "abhinav@tricog.com", "narula.anurag@innovaccer.com", "akshat.parik@datarobot.com",
    "arshiyan.shaikh@finicity.com", "aggarwalchetanaya@johndeere.com", "aditya.thaker@livingthings.ai",
    "arazdan@twilio.com", "aseem.shukla@morganstanley.com", "prashant.ramappa@intl.att.com",
    "snigdha.ahmed@syniverse.com", "bhavishya.pandit@ibm.com", "mithun.jain@empower-retirement.com",
    "anand.muglikar@perpetualblock.io", "jigyasa.singhal@sixt.com", "viren.aggregate@coinbase.com",
    "khadeer.shaik@bcone.com", "shubham.jain@hsc.com", "nizar.bhulani@rblbank.com",
    "vaibhav@nirvanatech.com", "mayank.sahdev@mobikwik.com", "mihir.kiri@roquette.com",
    "abhineet.srivastava@xperi.com", "anirban.biswas@schneider-electric.com", "aganguly@4crisk.ai",
    "nikhil.a@lifesight.io", "kkoparde@kenvue.com", "yogita.verma@netapp.com",
    "sooraj.raja@opstree.com", "ankur.biswal@worley.com", "aarohi@simplicontract.com",
    "rajan.g@wellsfargo.com", "sudhanshu.pandey@matchmove.cards", "prashant.gupta@intel.com",
    "sarvesh.maheshwari@databricks.com", "umamaheswarapragada@nbk.com", "dilip.singh@blackline.com",
    "ashrumochan.behera@ig.com", "jijo.jose@netradyne.com", "sachinlawange@eaton.com",
    "vitthalsing_gushinge@bmc.com", "priyank.mishra@amadeus.com", "mmaddali@cisco.com",
    "balachandra.sridhara@kpipartners.com", "aditya_aggarwal2@dell.com", "soumojit@walmart.com",
    "nirbhay.singh@krazybee.com", "ravirajgouda.patil@ericsson.com", "surekha.desai@agdata.com",
    "karan@eltropy.com", "pravin.sawant@helpshift.com", "varunma@zeta.tech",
    "ashwath@realyse.com", "skumar@concertai.com", "nikhil.sinha@adm.com",
    "harshit.mittal@delhivery.com", "adep@jio.com", "santhosh.vijayakumar@cars24.com",
    "ansuman.chand@daimler.com", "rahul.kamble@oportun.com", "sgrover@tata.com",
    "vijay.dasari@kimberly-clark.com", "anant@newme.asia", "kabrol@informatica.com",
    "sachin.tripathi@earnin.com", "asit.piri@escriba.de", "sukanta.nath@rapido.bike",
    "vaibhav.utekar@bureauveritas.com", "divya.gautam@spglobal.com", "karan.saini@mastercard.com",
    "poonam@therainman.in", "chetan.chavan@avalara.com", "ajain2@lululemon.com",
    "vishruth.dilip@ngenux.com", "swapnil.agashe@zeptonow.com", "arjun.janamatti@rockwellautomation.com",
    "arabinda.mohapatra@novartis.com", "sachin.gavankar@macomsolutions.com", "vivek.viswanathan@fedex.com",
    "patilyuvraj@deere.com", "bhubnesh.sharma@bajajfinserv.in", "rkhetan@egnyte.com",
    "kishor.khobre@ltimindtree.com", "puneet.gupta@volvo.com", "sourav@bosswallah.com",
    "rajwinder.singh@kone.com", "pradyumna.k.satapathy@gsk.com", "anupama@interviewstreet.com",
    "msharma@yieldengineering.com", "mohit.jaiswal@scopely.com", "karthikeyan.chandrasekar@hingehealth.com",
    "prabhu.govindan@socgen.com", "sriharimuralidhar@pvh.com", "aditya.gaurav@symphonyai.com",
    "mohnish.advani@nttdata.com", "valentina.joseph@thirdbridge.com", "suyash.k@turtlemint.com",
    "sjethani@enphaseenergy.com", "kartik.jain@jet2traveltech.com", "omkargawade@stockx.com",
    "vikas.shukla@abbott.com", "ratnakar.pandey@granicus.com", "ankit.bansal@appzen.com",
    "vicky.deshpande@coforge.com", "tarun@koracap.com", "shravan_danasala_shamayya@putnam.com",
    "harshit.gupta@cummins.com", "souvik.chowdhury@boomi.com", "ashukla@quinstreet.com",
    "shiji.cherian@digicert.com", "harishbabu.dharmalingam@elucidata.io", "devendra.singh@jiosaavn.com",
    "ashwin.agalcha@adyen.com", "amrendra@browserstack.com", "rishis@hdfclife.com",
    "balaji@merchantrms.com", "ssingh@truefit.com", "rajendra.bangar@aam.com",
    "arunav.sinha@boi.com", "pawan.gandhi@blueridgeglobal.com", "shiva.nidanampally@anaplan.com",
    "samir.shrouti@crisil.com", "amit.bauriya@motilaloswal.com", "dayakara.dagumati@transamerica.com",
    "yashgavali@jmangroup.com", "harshit.srivastava@mail.sezzle.com", "sangeetha.mahesh@inflexionanalytics.com",
    "ankit.singh@tredence.com", "mayank@goldcast.io", "skumar4@nalco.com",
    "priyanka.banerjee@impactanalytics.co", "shivaji.bhosale@kyndryl.com", "ravi@sapient.ai",
    "saurabh.keshari@herofutureenergies.com", "vishal.shinde@aciworldwide.com", "avinash.vishwakarma@stord.com",
    "abhishek.jaiswal@kornferry.com", "prasad.patunkar@medibuddy.in", "nayan.shah@akersolutions.com",
    "vijay@trmlabs.com", "jasleen.kathuria@beamsuntory.com", "subramanian.srinivasan@barclays.com",
    "raghavendra@alphastream.ai", "rushabh.doshi@solera.com", "amrita.anand@razor-group.com",
    "venkatesh.dhande@arisglobal.com", "bhanuchander.bingi@in.abb.com", "vimal.chaubey@croma.com",
    "hrushikesh.chavan@revvity.com", "avinash.kumar@stylumia.com", "akhilesh.rai@capgemini.com",
    "praveen.subramanian@uplight.com", "vijaykumarshenbagamoorthy@ninjacart.com", "achachra@godaddy.com",
    "aasingh@talend.com", "sudhanshu.tope@earlysalary.com", "alkesh.dagade@roche.com",
    "deepak.singh@verve.com", "samdarshi.shukla@lendenclub.com", "apoorva.abhishekh@idfcbank.com",
    "ayush.priya@cred.club", "manoj.a@iqvia.com", "ashish.kumar@sliceit.com",
    "mittinpreet.nayyar@cognite.com", "vivek.jain@hypersonix.ai", "rajmohan.mamidi@rubrik.com",
    "ishita.singla@theneostats.com", "prasad.jadhav@flexiloans.com", "surya@mindvalley.com",
    "prabhu.c@hcl.com", "poojain@convera.com", "bikash.gupta@damensch.com",
    "neeraj.navaratna@tigeranalytics.com", "manu.kohli@cogniable.tech", "kaniz.fatmashe@publicissapient.com",
    "biswajit.biswas@tataelxsi.com"
]

def extract_company_from_email(email):
    try:
        domain = email.split('@')[1].split('.')[0]
        if domain in ['co', 'in', 'org', 'com', 'it']:
            domain = email.split('@')[1].split('.')[1]
        mapping = {
            "pwc": "PwC", "hcltech": "HCLTech", "ey": "EY", "nab": "NAB",
            "ltimindtree": "LTIMindtree", "igtsolutions": "IGT Solutions"
        }
        return mapping.get(domain.lower(), domain.capitalize())
    except:
        return ""

def load_pending_queue():
    from db import is_already_sent
    from config import active_account
    
    # 1. Filter out already sent/invalid emails first, preserving their original index
    valid_targets = []
    for idx, email in enumerate(TARGET_EMAILS):
        email = email.strip()
        if not email or '@' not in email:
            continue
        if is_already_sent(email):
            continue
        valid_targets.append((idx, email))
        
    if not valid_targets:
        return []
        
    # 2. Segregate the remaining targets into 3 non-overlapping segments
    total_valid = len(valid_targets)
    part_size = (total_valid + 2) // 3  # ceiling division
    
    if active_account == "2":
        account_targets = valid_targets[part_size:part_size*2]
    elif active_account == "3":
        account_targets = valid_targets[part_size*2:]
    else:  # Account 1 (default)
        account_targets = valid_targets[:part_size]
        
    pending_leads = []
    for idx, email in account_targets:
        lead = {
            'index': idx,
            'name': '',
            'email': email,
            'company': extract_company_from_email(email),
            'role': 'Software Engineer',
            'priority': 1
        }
        pending_leads.append(lead)
    return pending_leads


def archive_and_remove_sent(sent_indices):
    if not sent_indices:
        return
    print(f"💾 Removing {len(sent_indices)} sent emails from queue_manager.py...")
    remaining_emails = [email for idx, email in enumerate(TARGET_EMAILS) if idx not in sent_indices]
    
    queue_manager_path = os.path.abspath(__file__)
    with open(queue_manager_path, 'r') as f:
        content = f.read()
        
    emails_list_str = "TARGET_EMAILS = [\n"
    for i in range(0, len(remaining_emails), 3):
        chunk = remaining_emails[i:i+3]
        line_str = "    " + ", ".join(f'"{email}"' for email in chunk)
        if i + 3 < len(remaining_emails):
            line_str += ","
        emails_list_str += line_str + "\n"
    emails_list_str += "]"

    import re
    new_content = re.sub(
        r'TARGET_EMAILS\s*=\s*\[.*?\]',
        emails_list_str,
        content,
        count=1,
        flags=re.DOTALL
    )

    with open(queue_manager_path, 'w') as f:
        f.write(new_content)
    print("Updated queue_manager.py: removed sent emails.")
