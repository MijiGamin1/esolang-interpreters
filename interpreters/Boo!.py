bftape = [0] #brainfuck tape
bfp = 0 #brainfuck pointer position
ip = [] #brainfuck loop starts

accumulator = 0

boocmd = {} #list of defined functions
b = "" #code in function
name = "" #name of function
paren = 0 #formatting function calls
defp = [] #^^^^^^^^^^^^^^^^^^^^^^^^^

i = 0

c = input("Input your Boo! program: \n") 
cmd = c

while i < len(cmd):
    match cmd[i]:
        case "-":
            accumulator -= 1
        case "A":
            print(accumulator)
        case "H": #HQ9+
            if cmd[i+1] == "[" and cmd[i+3] == "]":
                match cmd[i+2]:
                    case "1":
                        print("hello, world")
                    case "2":
                        print(c)
                    case "3":
                        print("99 bottles of beer on the wall,\n99 bottles of beer.\nTake one down, pass it around,\n98 bottles of beer on the wall.\n\n98 bottles of beer on the wall,\n98 bottles of beer.\nTake one down, pass it around,\n97 bottles of beer on the wall.\n\n97 bottles of beer on the wall,\n97 bottles of beer.\nTake one down, pass it around,\n96 bottles of beer on the wall.\n\n96 bottles of beer on the wall,\n96 bottles of beer.\nTake one down, pass it around,\n95 bottles of beer on the wall.\n\n95 bottles of beer on the wall,\n95 bottles of beer.\nTake one down, pass it around,\n94 bottles of beer on the wall.\n\n94 bottles of beer on the wall,\n94 bottles of beer.\nTake one down, pass it around,\n93 bottles of beer on the wall.\n\n93 bottles of beer on the wall,\n93 bottles of beer.\nTake one down, pass it around,\n92 bottles of beer on the wall.\n\n92 bottles of beer on the wall,\n92 bottles of beer.\nTake one down, pass it around,\n91 bottles of beer on the wall.\n\n91 bottles of beer on the wall,\n91 bottles of beer.\nTake one down, pass it around,\n90 bottles of beer on the wall.\n\n90 bottles of beer on the wall,\n90 bottles of beer.\nTake one down, pass it around,\n89 bottles of beer on the wall.\n\n89 bottles of beer on the wall,\n89 bottles of beer.\nTake one down, pass it around,\n88 bottles of beer on the wall.\n\n88 bottles of beer on the wall,\n88 bottles of beer.\nTake one down, pass it around,\n87 bottles of beer on the wall.\n\n87 bottles of beer on the wall,\n87 bottles of beer.\nTake one down, pass it around,\n86 bottles of beer on the wall.\n\n86 bottles of beer on the wall,\n86 bottles of beer.\nTake one down, pass it around,\n85 bottles of beer on the wall.\n\n85 bottles of beer on the wall,\n85 bottles of beer.\nTake one down, pass it around,\n84 bottles of beer on the wall.\n\n84 bottles of beer on the wall,\n84 bottles of beer.\nTake one down, pass it around,\n83 bottles of beer on the wall.\n\n83 bottles of beer on the wall,\n83 bottles of beer.\nTake one down, pass it around,\n82 bottles of beer on the wall.\n\n82 bottles of beer on the wall,\n82 bottles of beer.\nTake one down, pass it around,\n81 bottles of beer on the wall.\n\n81 bottles of beer on the wall,\n81 bottles of beer.\nTake one down, pass it around,\n80 bottles of beer on the wall.\n\n80 bottles of beer on the wall,\n80 bottles of beer.\nTake one down, pass it around,\n79 bottles of beer on the wall.\n\n79 bottles of beer on the wall,\n79 bottles of beer.\nTake one down, pass it around,\n78 bottles of beer on the wall.\n\n78 bottles of beer on the wall,\n78 bottles of beer.\nTake one down, pass it around,\n77 bottles of beer on the wall.\n\n77 bottles of beer on the wall,\n77 bottles of beer.\nTake one down, pass it around,\n76 bottles of beer on the wall.\n\n76 bottles of beer on the wall,\n76 bottles of beer.\nTake one down, pass it around,\n75 bottles of beer on the wall.\n\n75 bottles of beer on the wall,\n75 bottles of beer.\nTake one down, pass it around,\n74 bottles of beer on the wall.\n\n74 bottles of beer on the wall,\n74 bottles of beer.\nTake one down, pass it around,\n73 bottles of beer on the wall.\n\n73 bottles of beer on the wall,\n73 bottles of beer.\nTake one down, pass it around,\n72 bottles of beer on the wall.\n\n72 bottles of beer on the wall,\n72 bottles of beer.\nTake one down, pass it around,\n71 bottles of beer on the wall.\n\n71 bottles of beer on the wall,\n71 bottles of beer.\nTake one down, pass it around,\n70 bottles of beer on the wall.\n\n70 bottles of beer on the wall,\n70 bottles of beer.\nTake one down, pass it around,\n69 bottles of beer on the wall.\n\n69 bottles of beer on the wall,\n69 bottles of beer.\nTake one down, pass it around,\n68 bottles of beer on the wall.\n\n68 bottles of beer on the wall,\n68 bottles of beer.\nTake one down, pass it around,\n67 bottles of beer on the wall.\n\n67 bottles of beer on the wall,\n67 bottles of beer.\nTake one down, pass it around,\n66 bottles of beer on the wall.\n\n66 bottles of beer on the wall,\n66 bottles of beer.\nTake one down, pass it around,\n65 bottles of beer on the wall.\n\n65 bottles of beer on the wall,\n65 bottles of beer.\nTake one down, pass it around,\n64 bottles of beer on the wall.\n\n64 bottles of beer on the wall,\n64 bottles of beer.\nTake one down, pass it around,\n63 bottles of beer on the wall.\n\n63 bottles of beer on the wall,\n63 bottles of beer.\nTake one down, pass it around,\n62 bottles of beer on the wall.\n\n62 bottles of beer on the wall,\n62 bottles of beer.\nTake one down, pass it around,\n61 bottles of beer on the wall.\n\n61 bottles of beer on the wall,\n61 bottles of beer.\nTake one down, pass it around,\n60 bottles of beer on the wall.\n\n60 bottles of beer on the wall,\n60 bottles of beer.\nTake one down, pass it around,\n59 bottles of beer on the wall.\n\n59 bottles of beer on the wall,\n59 bottles of beer.\nTake one down, pass it around,\n58 bottles of beer on the wall.\n\n58 bottles of beer on the wall,\n58 bottles of beer.\nTake one down, pass it around,\n57 bottles of beer on the wall.\n\n57 bottles of beer on the wall,\n57 bottles of beer.\nTake one down, pass it around,\n56 bottles of beer on the wall.\n\n56 bottles of beer on the wall,\n56 bottles of beer.\nTake one down, pass it around,\n55 bottles of beer on the wall.\n\n55 bottles of beer on the wall,\n55 bottles of beer.\nTake one down, pass it around,\n54 bottles of beer on the wall.\n\n54 bottles of beer on the wall,\n54 bottles of beer.\nTake one down, pass it around,\n53 bottles of beer on the wall.\n\n53 bottles of beer on the wall,\n53 bottles of beer.\nTake one down, pass it around,\n52 bottles of beer on the wall.\n\n52 bottles of beer on the wall,\n52 bottles of beer.\nTake one down, pass it around,\n51 bottles of beer on the wall.\n\n51 bottles of beer on the wall,\n51 bottles of beer.\nTake one down, pass it around,\n50 bottles of beer on the wall.\n\n50 bottles of beer on the wall,\n50 bottles of beer.\nTake one down, pass it around,\n49 bottles of beer on the wall.\n\n49 bottles of beer on the wall,\n49 bottles of beer.\nTake one down, pass it around,\n48 bottles of beer on the wall.\n\n48 bottles of beer on the wall,\n48 bottles of beer.\nTake one down, pass it around,\n47 bottles of beer on the wall.\n\n47 bottles of beer on the wall,\n47 bottles of beer.\nTake one down, pass it around,\n46 bottles of beer on the wall.\n\n46 bottles of beer on the wall,\n46 bottles of beer.\nTake one down, pass it around,\n45 bottles of beer on the wall.\n\n45 bottles of beer on the wall,\n45 bottles of beer.\nTake one down, pass it around,\n44 bottles of beer on the wall.\n\n44 bottles of beer on the wall,\n44 bottles of beer.\nTake one down, pass it around,\n43 bottles of beer on the wall.\n\n43 bottles of beer on the wall,\n43 bottles of beer.\nTake one down, pass it around,\n42 bottles of beer on the wall.\n\n42 bottles of beer on the wall,\n42 bottles of beer.\nTake one down, pass it around,\n41 bottles of beer on the wall.\n\n41 bottles of beer on the wall,\n41 bottles of beer.\nTake one down, pass it around,\n40 bottles of beer on the wall.\n\n40 bottles of beer on the wall,\n40 bottles of beer.\nTake one down, pass it around,\n39 bottles of beer on the wall.\n\n39 bottles of beer on the wall,\n39 bottles of beer.\nTake one down, pass it around,\n38 bottles of beer on the wall.\n\n38 bottles of beer on the wall,\n38 bottles of beer.\nTake one down, pass it around,\n37 bottles of beer on the wall.\n\n37 bottles of beer on the wall,\n37 bottles of beer.\nTake one down, pass it around,\n36 bottles of beer on the wall.\n\n36 bottles of beer on the wall,\n36 bottles of beer.\nTake one down, pass it around,\n35 bottles of beer on the wall.\n\n35 bottles of beer on the wall,\n35 bottles of beer.\nTake one down, pass it around,\n34 bottles of beer on the wall.\n\n34 bottles of beer on the wall,\n34 bottles of beer.\nTake one down, pass it around,\n33 bottles of beer on the wall.\n\n33 bottles of beer on the wall,\n33 bottles of beer.\nTake one down, pass it around,\n32 bottles of beer on the wall.\n\n32 bottles of beer on the wall,\n32 bottles of beer.\nTake one down, pass it around,\n31 bottles of beer on the wall.\n\n31 bottles of beer on the wall,\n31 bottles of beer.\nTake one down, pass it around,\n30 bottles of beer on the wall.\n\n30 bottles of beer on the wall,\n30 bottles of beer.\nTake one down, pass it around,\n29 bottles of beer on the wall.\n\n29 bottles of beer on the wall,\n29 bottles of beer.\nTake one down, pass it around,\n28 bottles of beer on the wall.\n\n28 bottles of beer on the wall,\n28 bottles of beer.\nTake one down, pass it around,\n27 bottles of beer on the wall.\n\n27 bottles of beer on the wall,\n27 bottles of beer.\nTake one down, pass it around,\n26 bottles of beer on the wall.\n\n26 bottles of beer on the wall,\n26 bottles of beer.\nTake one down, pass it around,\n25 bottles of beer on the wall.\n\n25 bottles of beer on the wall,\n25 bottles of beer.\nTake one down, pass it around,\n24 bottles of beer on the wall.\n\n24 bottles of beer on the wall,\n24 bottles of beer.\nTake one down, pass it around,\n23 bottles of beer on the wall.\n\n23 bottles of beer on the wall,\n23 bottles of beer.\nTake one down, pass it around,\n22 bottles of beer on the wall.\n\n22 bottles of beer on the wall,\n22 bottles of beer.\nTake one down, pass it around,\n21 bottles of beer on the wall.\n\n21 bottles of beer on the wall,\n21 bottles of beer.\nTake one down, pass it around,\n20 bottles of beer on the wall.\n\n20 bottles of beer on the wall,\n20 bottles of beer.\nTake one down, pass it around,\n19 bottles of beer on the wall.\n\n19 bottles of beer on the wall,\n19 bottles of beer.\nTake one down, pass it around,\n18 bottles of beer on the wall.\n\n18 bottles of beer on the wall,\n18 bottles of beer.\nTake one down, pass it around,\n17 bottles of beer on the wall.\n\n17 bottles of beer on the wall,\n17 bottles of beer.\nTake one down, pass it around,\n16 bottles of beer on the wall.\n\n16 bottles of beer on the wall,\n16 bottles of beer.\nTake one down, pass it around,\n15 bottles of beer on the wall.\n\n15 bottles of beer on the wall,\n15 bottles of beer.\nTake one down, pass it around,\n14 bottles of beer on the wall.\n\n14 bottles of beer on the wall,\n14 bottles of beer.\nTake one down, pass it around,\n13 bottles of beer on the wall.\n\n13 bottles of beer on the wall,\n13 bottles of beer.\nTake one down, pass it around,\n12 bottles of beer on the wall.\n\n12 bottles of beer on the wall,\n12 bottles of beer.\nTake one down, pass it around,\n11 bottles of beer on the wall.\n\n11 bottles of beer on the wall,\n11 bottles of beer.\nTake one down, pass it around,\n10 bottles of beer on the wall.\n\n10 bottles of beer on the wall,\n10 bottles of beer.\nTake one down, pass it around,\n9 bottles of beer on the wall.\n\n9 bottles of beer on the wall,\n9 bottles of beer.\nTake one down, pass it around,\n8 bottles of beer on the wall.\n\n8 bottles of beer on the wall,\n8 bottles of beer.\nTake one down, pass it around,\n7 bottles of beer on the wall.\n\n7 bottles of beer on the wall,\n7 bottles of beer.\nTake one down, pass it around,\n6 bottles of beer on the wall.\n\n6 bottles of beer on the wall,\n6 bottles of beer.\nTake one down, pass it around,\n5 bottles of beer on the wall.\n\n5 bottles of beer on the wall,\n5 bottles of beer.\nTake one down, pass it around,\n4 bottles of beer on the wall.\n\n4 bottles of beer on the wall,\n4 bottles of beer.\nTake one down, pass it around,\n3 bottles of beer on the wall.\n\n3 bottles of beer on the wall,\n3 bottles of beer.\nTake one down, pass it around,\n2 bottles of beer on the wall.\n\n2 bottles of beer on the wall,\n2 bottles of beer.\nTake one down, pass it around,\n1 bottles of beer on the wall.\n\n1 bottles of beer on the wall,\n1 bottles of beer.\nTake one down, pass it around,\n0 bottles of beer on the wall.\n\n")
                    case "4":
                        accumulator += 1
        case "B": #NEST HELL INBOUND!!!!!!!!!!!!!!!!
            if cmd[i+1] == "F": #checking if it's brainfuck
                if cmd[i+2] == "[" and cmd[i+4] == "]":
                    match cmd[i+3]:
                        case "1":
                            bfp += 1
                            if bfp > len(bftape):
                                bftape.append(0)
                        case "2":
                            if bfp != 0:
                                bfp -= 1
                        case "3":
                            bftape[bfp] = (bftape[bfp] + 1) % 256
                        case "4":
                            bftape[bfp] = (bftape[bfp] - 1) % 256
                        case "5":
                            print(chr(bftape[bfp]))
                        case "6":
                            bftape[bfp] = int(input("Enter integer: "))
                        case "7":
                            ip.append(i+4)
                        case "8":
                            if bftape[bfp] != 0:
                                i = ip[len(ip)-1]
                            else:
                                ip.pop()
            else: #function calls
                defp.append(i)
                j = i
                i += 2
                while cmd[j] != ")":
                    paren += 1
                    j += 1
                while cmd[j] != "]":
                    paren -= 1
                    j -= 1
                while i != j-1:
                    b += cmd[i]
                    i += 1
                b += cmd[i]
                i += 3
                while cmd[i] != ")":
                    name += cmd[i]
                    i += 1
                defp.append(i)
                boocmd[name] = b
                cmd = cmd.replace(cmd[defp[0]:defp[1]], "") #warning: use VERY specific function call names, or it will replace it. do not use "t" and "truthmachine" because it will replace all the "t"s with the "t" code
                cmd = cmd.replace(name, boocmd[name]) #replace all instances of function call
                i = defp[0]
                b = ""
                name = ""
                defp = []
    i += 1