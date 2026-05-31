import yfinance as yf
import requests
import time

# =========================
# TELEGRAM SETTINGS
# =========================

BOT_TOKEN = "8637373410:AAGWzxnLMK6LY5uwtcJ1FZT3IFXCi-gwr4A"
CHAT_ID = "1831326664"

# =========================
# STOCK LIST
# =========================

stocks = [
     'AADHARHFC.NS', 'AARTIIND.NS', 'AARTIPHARM.NS', 'AAVAS.NS', 'ABDL.NS', 'ABFRL.NS', 'ABLBL.NS', 'ABREL.NS', 'ACE.NS', 'ACI.NS', 'ACMESOLAR.NS', 'AEGISVOPAK.NS', 'AEQUS.NS', 'AEROFLEX.NS', 'AETHER.NS', 'AFCONS.NS', 'AFFLE.NS', 'AGARWALEYE.NS', 'AHLUCONT.NS', 'AJAXENGG.NS', 'AKUMS.NS', 'ALIVUS.NS', 'ALKYLAMINE.NS', 'ALOKINDS.NS', 'AMAGI.NS', 'ANANTRAJ.NS', 'ANURAS.NS', 'APLLTD.NS', 'APOLLO.NS', 'APOLLOTYRE.NS', 'APTUS.NS', 'ARE&M.NS', 'ARVIND.NS', 'ARVINDFASN.NS', 'ASAHIINDIA.NS', 'ASHAPURMIN.NS', 'ASKAUTOLTD.NS', 'ASTRAMICRO.NS', 'ASTRAZEN.NS', 'ATLANTAELE.NS', 'ATUL.NS', 'AVALON.NS', 'AVANTIFEED.NS', 'AVL.NS', 'AWL.NS', 'AXISCADES.NS', 'AZAD.NS', 'BAJAJCON.NS', 'BALAMINES.NS', 'BALRAMCHIN.NS', 'BALUFORGE.NS', 'BANCOINDIA.NS', 'BASF.NS', 'BATAINDIA.NS', 'BAYERCROP.NS', 'BBOX.NS', 'BBTC.NS', 'BECTORFOOD.NS', 'BELRISE.NS', 'BEML.NS', 'BIKAJI.NS', 'BIRLACORPN.NS', 'BLACKBUCK.NS', 'BLS.NS', 'BLUEDART.NS', 'BLUEJET.NS', 'BLUESTONE.NS', 'BORORENEW.NS', 'BOSCH-HCIL.NS', 'BRIGADE.NS', 'BSOFT.NS', 'CAMPUS.NS', 'CAMS.NS', 'CANFINHOME.NS', 'CANHLIFE.NS', 'CAPLIPOINT.NS', 'CARBORUNIV.NS', 'CARTRADE.NS', 'CASTROLIND.NS', 'CCL.NS', 'CEATLTD.NS', 'CEIGALL.NS', 'CELLO.NS', 'CEMPRO.NS', 'CENTUM.NS', 'CENTURYPLY.NS', 'CERA.NS', 'CESC.NS', 'CGCL.NS', 'CHALET.NS', 'CHAMBLFERT.NS', 'CHENNPETRO.NS', 'CHOICEIN.NS', 'CIEINDIA.NS', 'CLEAN.NS', 'CLEANMAX.NS', 'CMSINFO.NS', 'COHANCE.NS', 'CONCORDBIO.NS', 'CRAFTSMAN.NS', 'CREDITACC.NS', 'CROMPTON.NS', 'CSBBANK.NS', 'CUB.NS', 'CUPID.NS', 'CYIENT.NS', 'DATAPATTNS.NS', 'DBL.NS', 'DBREALTY.NS', 'DCBBANK.NS', 'DCMSHRIRAM.NS', 'DEEPAKFERT.NS', 'DEEPAKNTR.NS', 'DEVYANI.NS', 'DHANUKA.NS', 'DIACABS.NS', 'DODLA.NS', 'DOMS.NS', 'DYNAMATECH.NS', 'E2E.NS', 'EBGNG.NS', 'ECLERX.NS', 'EDELWEISS.NS', 'EIDPARRY.NS', 'EIHOTEL.NS', 'ELECON.NS', 'ELGIEQUIP.NS', 'EMAMILTD.NS', 'EMBDL.NS', 'EMMVEE.NS', 'ENGINERSIN.NS', 'ENTERO.NS', 'EPIGRAL.NS', 'EPL.NS', 'EQUITASBNK.NS', 'ERIS.NS', 'ESABINDIA.NS', 'ETHOSLTD.NS', 'EUREKAFORB.NS', 'FDC.NS', 'FEDFINA.NS', 'FIEMIND.NS', 'FINCABLES.NS', 'FINEORG.NS', 'FINPIPE.NS', 'FIRSTCRY.NS', 'FIVESTAR.NS', 'FRACTAL.NS', 'FSL.NS', 'GABRIEL.NS', 'GAEL.NS', 'GALAXYSURF.NS', 'GALLANTT.NS', 'GANESHHOU.NS', 'GARFIBRES.NS', 'GENUSPOWER.NS', 'GESHIP.NS', 'GMDCLTD.NS', 'GMRP&UI.NS', 'GNFC.NS', 'GODREJAGRO.NS', 'GOKEX.NS', 'GOKULAGRO.NS', 'GPIL.NS', 'GPPL.NS', 'GRANULES.NS', 'GRAPHITE.NS', 'GRAVITA.NS', 'GREENLAM.NS', 'GRINDWELL.NS', 'GRINFRA.NS', 'GRWRHITECH.NS', 'GSFC.NS', 'GVPIL.NS', 'HAPPSTMNDS.NS', 'HAPPYFORGE.NS', 'HATSUN.NS', 'HBLENGINE.NS', 'HCC.NS', 'HCG.NS', 'HEG.NS', 'HMT.NS', 'HNDFDS.NS', 'HOMEFIRST.NS', 'HONASA.NS', 'ICIL.NS', 'ICRA.NS', 'IEX.NS', 'IFBIND.NS', 'IFCI.NS', 'IGIL.NS', 'IGL.NS', 'IIFL.NS', 'IIFLCAPS.NS', 'IMFA.NS', 'INDGN.NS', 'INDIACEM.NS', 'INDIAGLYCO.NS', 'INDIAMART.NS', 'INDIASHLTR.NS', 'INGERRAND.NS', 'INOXGREEN.NS', 'INOXINDIA.NS', 'INOXWIND.NS', 'INTELLECT.NS', 'IRCON.NS', 'ISGEC.NS', 'IXIGO.NS', 'J&KBANK.NS', 'JAIBALAJI.NS', 'JAINREC.NS', 'JAMNAAUTO.NS', 'JAYNECOIND.NS', 'JBMA.NS', 'JINDALSAW.NS', 'JKLAKSHMI.NS', 'JKPAPER.NS', 'JKTYRE.NS', 'JLHL.NS', 'JMFINANCIL.NS', 'JPPOWER.NS', 'JSFB.NS', 'JSLL.NS', 'JSWCEMENT.NS', 'JSWDULUX.NS', 'JSWHL.NS', 'JUBLINGREA.NS', 'JUBLPHARMA.NS', 'JWL.NS', 'JYOTHYLAB.NS', 'JYOTICNC.NS', 'KAJARIACER.NS', 'KALPATARU.NS', 'KANSAINER.NS', 'KAYNES.NS', 'KEC.NS', 'KENNAMET.NS', 'KFINTECH.NS', 'KINGFA.NS', 'KIOCL.NS', 'KIRLFER.NS', 'KIRLOSBROS.NS', 'KIRLPNU.NS', 'KOVAI.NS', 'KPIGREEN.NS', 'KPIL.NS', 'KPITTECH.NS', 'KRBL.NS', 'KRN.NS', 'KSB.NS', 'KSHINTL.NS', 'KTKBANK.NS', 'KWIL.NS', 'LATENTVIEW.NS', 'LEMONTREE.NS', 'LLOYDSENGG.NS', 'LLOYDSENT.NS', 'LMW.NS', 'LOTUSDEV.NS', 'LTFOODS.NS', 'LUMAXIND.NS', 'LUMAXTECH.NS', 'MAHLIFE.NS', 'MAHSCOOTER.NS', 'MAHSEAMLES.NS', 'MANORAMA.NS', 'MANYAVAR.NS', 'MARKSANS.NS', 'MASFIN.NS', 'MASTEK.NS', 'MAXESTATES.NS', 'MEDPLUS.NS', 'METROPOLIS.NS', 'MGL.NS', 'MIDHANI.NS', 'MINDACORP.NS', 'MMTC.NS', 'MOIL.NS', 'MTARTECH.NS', 'NATCOPHARM.NS', 'NAVA.NS', 'NAZARA.NS', 'NCC.NS', 'NEOGEN.NS', 'NEPHROPLUS.NS', 'NESCO.NS', 'NEULANDLAB.NS', 'NEWGEN.NS', 'NIRLON.NS', 'NIVABUPA.NS', 'NSLNISP.NS', 'NUVOCO.NS', 'OLAELEC.NS', 'OLECTRA.NS', 'OMNI.NS', 'ONESOURCE.NS', 'ORKLAINDIA.NS', 'PARADEEP.NS', 'PARAS.NS', 'PARKHOSPS.NS', 'PCBL.NS', 'PCJEWELLER.NS', 'PFIZER.NS', 'PFOCUS.NS', 'PGEL.NS', 'PGHL.NS', 'PGIL.NS', 'PICCADIL.NS', 'PINELABS.NS', 'PNCINFRA.NS', 'PNGJL.NS', 'POLYMED.NS', 'POWERICA.NS', 'POWERMECH.NS', 'PPLPHARMA.NS', 'PRAJIND.NS', 'PRECWIRE.NS', 'PRICOLLTD.NS', 'PRIVISCL.NS', 'PRSMJOHNSN.NS', 'PRUDENT.NS', 'PSB.NS', 'PTC.NS', 'PTCIL.NS', 'PURVA.NS', 'PVRINOX.NS', 'QPOWER.NS', 'RAILTEL.NS', 'RAIN.NS', 'RAINBOW.NS', 'RAMCOCEM.NS', 'RATEGAIN.NS', 'RATNAMANI.NS', 'RBLBANK.NS', 'RCF.NS', 'REDINGTON.NS', 'REDTAPE.NS', 'RELAXO.NS', 'RELIGARE.NS', 'RESPONIND.NS', 'RHIM.NS', 'RITES.NS', 'RKFORGE.NS', 'RPOWER.NS', 'RRKABEL.NS', 'RTNPOWER.NS', 'RUBICON.NS', 'RUSTOMJEE.NS', 'SAATVIKGL.NS', 'SAFARI.NS', 'SAGILITY.NS', 'SAILIFE.NS', 'SAMMAANCAP.NS', 'SANDUMA.NS', 'SANOFI.NS', 'SANOFICONR.NS', 'SANSERA.NS', 'SAPPHIRE.NS', 'SARDAEN.NS', 'SAREGAMA.NS', 'SBFC.NS', 'SCI.NS', 'SEDEMAC.NS', 'SENCO.NS', 'SENORES.NS', 'SFL.NS', 'SGMART.NS', 'SHADOWFAX.NS', 'SHAILY.NS', 'SHAKTIPUMP.NS', 'SHARDACROP.NS', 'SHILPAMED.NS', 'SHREEJISPG.NS', 'SHRIPISTON.NS', 'SIGMAADV.NS', 'SIGNATURE.NS', 'SIS.NS', 'SJS.NS', 'SKFINDIA.NS', 'SKFINDUS.NS', 'SKIPPER.NS', 'SKYGOLD.NS', 'SMLMAH.NS', 'SOBHA.NS', 'SONATSOFTW.NS', 'SOUTHBANK.NS', 'SPARC.NS', 'SPLPETRO.NS', 'STAR.NS', 'STARCEMENT.NS', 'SUDARSCHEM.NS', 'SUDEEPPHRM.NS', 'SUNDRMFAST.NS', 'SUNFLAG.NS', 'SUNTV.NS', 'SUPRAJIT.NS', 'SUPRIYA.NS', 'SURYAROSNI.NS', 'SUVEN.NS', 'SWANCORP.NS', 'SWANDEF.NS', 'SYNGENE.NS', 'SYRMA.NS', 'TANLA.NS', 'TARIL.NS', 'TATACHEM.NS', 'TBOTEK.NS', 'TCI.NS', 'TDPOWERSYS.NS', 'TECHNOE.NS', 'TEGA.NS', 'TEJASNET.NS', 'THANGAMAYL.NS', 'THELEELA.NS', 'THYROCARE.NS', 'TI.NS', 'TIIL.NS', 'TIMETECHNO.NS', 'TIPSMUSIC.NS', 'TITAGARH.NS', 'TMB.NS', 'TRANSRAILL.NS', 'TRAVELFOOD.NS', 'TRIDENT.NS', 'TRITURBINE.NS', 'TRIVENI.NS', 'TSFINV.NS', 'TTKPRESTIG.NS', 'TTML.NS', 'TVSSCS.NS', 'UJJIVANSFB.NS', 'URBANCO.NS', 'USHAMART.NS', 'UTIAMC.NS', 'UTLSOLAR.NS', 'V2RETAIL.NS', 'VARROC.NS', 'VENTIVE.NS', 'VESUVIUS.NS', 'VGUARD.NS', 'VIJAYA.NS', 'VIKRAMSOLR.NS', 'VINATIORGA.NS', 'VIYASH.NS', 'VMART.NS', 'VOLTAMP.NS', 'VTL.NS', 'WAAREERTL.NS', 'WABAG.NS', 'WELENT.NS', 'WELSPUNLIV.NS', 'WESTLIFE.NS', 'WEWORK.NS', 'WHIRLPOOL.NS', 'YATHARTH.NS', 'ZEEL.NS', 'ZENSARTECH.NS', 'ZENTEC.NS', 'ZYDUSWELL.NS'
]

# =========================
# TELEGRAM FUNCTION
# =========================

def send_telegram(msg):

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": msg
        }
    )

# Duplicate alerts block
alerted = set()

# =========================
# NOVA SCANNER
# =========================

while True:

    print("🚀 NOVA SCAN STARTED 🚀")

    for stock in stocks:

      try:

        print(f"Scanning {stock}")

        data = yf.download(
            stock,
            period="max",
            interval="1wk",
            progress=False,
            auto_adjust=True
        )

        if data.empty or len(data) < 104:
            continue

        latest_close = data["Close"].iloc[-1]

        if hasattr(latest_close, "item"):
            latest_close = latest_close.item()

        resistance = None
        resistance_age = None

        current_index = len(data) - 1

        # Minimum 2 year old resistance
        for i in range(len(data) - 105):

            high = data["High"].iloc[i]

            try:
                high = float(high)
            except:
                high = float(high.iloc[0])

            future_high = data["High"].iloc[i+1:].max()

            try:
                future_high = float(future_high)
            except:
                future_high = float(future_high.iloc[0])

            if high >= future_high:

                age_weeks = current_index - i

                if age_weeks >= 104:

                    resistance = high
                    resistance_age = round(age_weeks / 52, 1)

        if resistance is None:
            continue

        distance_pct = (
            (resistance - latest_close)
            / resistance
        ) * 100

        if 0 <= distance_pct <= 10:

            key = f"{stock}_{resistance}"

            if key not in alerted:

                message = f"""
🚨 NOVA PRIME ALERT 🚨

Stock: {stock}

CMP: ₹{latest_close:.2f}

Resistance: ₹{resistance:.2f}

Resistance Age:
{resistance_age} Years

Distance To BO:
{distance_pct:.2f}%

Setup:
Multi-Year Resistance Near Breakout
"""

                print(message)

                send_telegram(message)

                alerted.add(key)

      except Exception as e:

        print(f"Error in {stock}: {e}")

print("😴 Waiting 1 Hour...")
time.sleep(3600)
