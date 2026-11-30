s=open("part2.md").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    s=s.replace(a,b)
rep("and two thirds of a fixed depth needs a third of... (see Example 11). The same relation","and a case of half the depth needs a quarter of the time (Example 11). The same relation")
rep("For the gear of Example 8 carburized","For the gear of Example 9 carburized")
rep(" on an unetched-area basis of 1 in$^2$ of the picture."," of the picture.")
rep("At 700 deg C (973 K) the carbon coefficient is about 10$^9$ times larger.","At 700 deg C (973 K) the carbon coefficient is about 3 million times larger (Example 7).")
rep("- **Doubling of rate.** Near 900 deg C a rise of about 40 to 50 K roughly doubles $D$ for carbon in $\\gamma$-iron; carburizing times are therefore very sensitive to furnace temperature.","- **Sensitivity.** Near 900 deg C a rise of 50 K raises $D$ for carbon in $\\gamma$-iron by about 86 % (Example 10); carburizing times are therefore very sensitive to furnace temperature.")
old=s[s.index("| Diffusing species | Host |"):s.index("![[4.2-10-arrhenius")]
new="""| Diffusing species | Host | $D_0$ (m$^2$/s) | $Q_d$ (kJ/mol) | Temperature (deg C) | $D$ at that temperature (m$^2$/s) |
|---|---|---|---|---|---|
| C | $\\alpha$-Fe (BCC) | $6.2\\times10^{-7}$ | 80 | 700 | $3.1\\times10^{-11}$ |
| C | $\\gamma$-Fe (FCC) | $2.3\\times10^{-5}$ | 148 | 900 | $5.9\\times10^{-12}$ |
| Fe | $\\alpha$-Fe (BCC) | $2.8\\times10^{-4}$ | 251 | 700 | $9.4\\times10^{-18}$ |
| Fe | $\\gamma$-Fe (FCC) | $5.0\\times10^{-5}$ | 284 | 900 | $1.1\\times10^{-17}$ |
| Cu | Cu | $7.8\\times10^{-5}$ | 211 | 700 | $3.7\\times10^{-16}$ |
| Zn | Cu | $2.4\\times10^{-5}$ | 189 | 700 | $1.7\\times10^{-15}$ |
| Al | Al | $2.3\\times10^{-4}$ | 144 | 500 | $4.3\\times10^{-14}$ |
| Cu | Al | $6.5\\times10^{-5}$ | 136 | 500 | $4.2\\times10^{-14}$ |

The $\\alpha$ phase of iron exists below 912 deg C and the $\\gamma$ phase between 912 and 1394 deg C, so each iron value is given inside its own range.

"""
s=s.replace(old,new)
rep("=6.2\\times10^{-7}\\exp(-9.889)=3.2\\times10^{-11}","=6.2\\times10^{-7}\\exp(-9.889)=3.1\\times10^{-11}")
rep("=2.8\\times10^{-4}\\exp(-31.03)=9.5\\times10^{-18}","=2.8\\times10^{-4}\\exp(-31.03)=9.4\\times10^{-18}")
rep("Ratio: $D_{\\text{C}}/D_{\\text{Fe}}=3.4\\times10^{6}$.","Ratio: $D_{\\text{C}}/D_{\\text{Fe}}=3.1\\times10^{-11}/9.4\\times10^{-18}=3.4\\times10^{6}$.")
rep("> Carbon diffuses about a million times faster than iron at 700 deg C (about $3\\times10^{6}$). At 900 deg C in the BCC phase the ratio would be about $10^{5}$; the diffusion of iron atoms is negligible on the time scale of a heat treatment.[^ex7]","> Carbon diffuses about $3.4\\times10^{6}$ times faster than iron in BCC iron at 700 deg C. The diffusion of the iron atoms themselves is negligible on the time scale of a heat treatment.")
rep("using the table above.","using the data above.")
rep(" A shortcut check: $D$ at 1100 K sits between the two given values, as it must, and its logarithm is near the middle of theirs weighted by $1/T$.","")
rep("=0.35+0.851(0.05)=0.3926$","=0.35+0.851(0.05)=0.392$")
rep("(0.3926)^2}","(0.392)^2}")
rep("$t=\\dfrac{2.5\\times10^{-7}}{6.78\\times10^{-12}}=3.69\\times10^{4}\\ \\text{s}=10.3\\ \\text{h}$","$t=\\dfrac{2.5\\times10^{-7}}{6.76\\times10^{-12}}=3.70\\times10^{4}\\ \\text{s}=10.3\\ \\text{h}$")
rep("=1.770\\sqrt{2.336\\times10^{-7}}=1.770(4.833","=1.771\\sqrt{2.336\\times10^{-7}}=1.771(4.833")
rep("**liquid** (molten cyanide-free salt bath; the cyanide bath is cyaniding, 9.3)","**liquid** (molten salt bath, a thinner case than pack or gas; with sodium cyanide the process is cyaniding, Section 9.3)")
rep("at about **500 to 550 deg C (about 900 to 1020 deg F)**","at about **500 to 550 deg C (about 930 to 1020 deg F)**")
rep("The case is thin (about 0.1 to 0.6 mm)","The case is thin (about 0.1 to 0.7 mm)")
rep("| **Carbonitriding** | C and N together | gas atmosphere of carburizing gas and ammonia, about 700 to 900 deg C | lower temperature than carburizing; gives hardenability to a thin case |\n| **Carburizing and nitriding simultaneously** | C and N | the process name board items give is **carbonitriding** | |\n","| **Carbonitriding** | C and N together | gas atmosphere of carburizing gas and ammonia, about 700 to 900 deg C | carburizing and nitriding at the same time; lower temperature than carburizing; hardens a thin case |\n")
rep("about 850 deg C (1550 deg F)","about 845 deg C (1550 deg F)")
rep("Common etchants for steel are **nital** (2 % nitric acid in ethyl alcohol) and **picral** (5 % picric acid in ethyl alcohol); picral is preferred for pearlitic structures and for cast iron and medium- and high-carbon steel.","Common etchants for steel are **nital** (2 % nitric acid in ethyl alcohol) and **picral** (5 % picric acid in ethyl alcohol); both are used for medium- and high-carbon steel, pearlitic steel and cast iron, and picral resolves the pearlite lamellae best.")
open("part2.md","w").write(s)
print("done")
