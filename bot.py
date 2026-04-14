import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

addresses = [
    "0xf466729D760e8AF856a6535C50a30847fdB1107B",
    "0x6471f7AAcA225dB0e560047FF075a9E02ECe0882",
    "0x8A806A0eC49c60246aD5427eDBA515E36a487067",
    "0x98F7af5A29D57aF7cfDB1f78d0f326101d5e5199",
    "0x401A0ebEFEe1D6250e5A414Eca1Fbf2c16C4aEAC",
    "0xE05c60aDAe52E89C6041f0a4740F79F73019844c",
    "0x743F6f82Caf36A94Ce8C16355AbfF108d0894D72",
    "0x4DBd9b3B5801cAe64d7EE763b9458f43706cf08d",
    "0x49F9d124d0211d8b7E5D79cCa2458aE4D9d8534F",
    "0x94877A4512680ea7AC3130BAcda18e3705f3DB0d",
    "0xcD51d0c5C0DE211530496DBc15FCd6f4eb5fd5BC",
    "0xF591D2CC71642f48F718b1186C9D095FD944d6cF",
    "0xBD45c9B15C0902509Ce64Ac27E3438FF3F7B2237",
    "0x60069F8CB074136e4f68A80a77EB3047aAe8810B",
    "0x3b677CC60c64430eaeA4fB6c86063F947e530DEe",
    "0x828A2Ac6d9fbf5D1c118eA5c0d8933106FF2D4D5",
    "0xca4421194a68c0BAAA4820df4C0567D6D230FF16",
    "0x9BE0c90Ab970F99bd58bD65F51fD42E958D4456A",
    "0xD8BaDa6bdEF59C758b286f6BC52122250aA5C06c",
    "0x99DBD5B27c21c36ae4453BF02BA2600bBf8B1A48",
    "0x7d1662D08208FA0F00222Faa232f05bc22b44f36",
    "0x624C366360C91FAC4Ff62705f2fc8acEC5d41b72",
    "0x0FB6EBB5A9140d5DbdddC3D99C4fA0070B2f29BA",
    "0xdCE25cA64B173B278cbdCb30f9C62E0f8bE8134D",
    "0x7611a066c5ACe9381ebE379E65965F6d9F46AaAA",
    "0xC3327F773386eAF7D898D850abAF94Ff59FdA7b7",
    "0x7676215Fe4bb82f68a052F48eAb2359341a897A6",
    "0xa328A7Da7973Afe82FBb7a4153CF93Bf86452956",
    "0x866797450442642DD38aBe253eBf3e78596F4729",
    "0xe1496ba197bdb974f6aA5E4fEf5191342789Fc97",
    "0xE5ad025F7617518F51eE653804693e38439D249f",
    "0xeE819B094943572D3C879946ADaA8e332F17b0A3",
    "0x9185c968cE57d83b604fDB9AEcbef6B794E5301c",
    "0xD3EdAB404cd7602c428F260708A727729782e53D",
    "0x8952cd1Bc903E6C26510Eda1c4248F927C5774f6"
]

used = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.message.from_user.id

    if uid in used:
        await update.message.reply_text("You already received an address ❗")
        return

    if not addresses:
        await update.message.reply_text("No more addresses available ❌")
        return

    addr = addresses.pop(0)
    used.add(uid)

    await update.message.reply_text(addr)

app = ApplicationBuilder().token(os.getenv("BOT_TOKEN")).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
