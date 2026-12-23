#! /usr/bin/env python3
# -*- coding: utf-8 -*-

from tkinter import*
from PIL import Image
from operator import xor
from random import randint
from os.path import splitext
from tkinter import filedialog
import time

class System_AES():
    def __init__(self):
        # self.Nbre_block : correspond au nombre de lignes et de colonnes de chaque matrice du message.
        # self.Nbre_cle : correspond au nombre de lignes de chaque matrice de la clé.
        # self.Nbre_Tour : correspond au nombre de tours ou de fois qu'un texte sera cripté.
        self.cle, self.Chiffrement, self.Nbre_Tour, self.Nbre_block, self.Nbre_cle = "", "", 10, 4, 4
        self.Type_fichier, self.RGBA, self.filename = "", 0, ""
        self.width, self.height, self.ImageCopy = 0, 0, ""
        #--------------------------------------------------------------------------------------------------------------------------------------------------------------
        self.SubBytes =[["63", "7c", "77", "7b", "f2", "6b", "6f", "c5", "30", "01", "67", "2b", "fe", "d7", "ab", "76"],
                        ["ca", "82", "c9", "7d", "fa", "59", "47", "f0", "ad", "d4", "a2", "af", "9c", "a4", "72", "c0"],
                        ["b7", "fd", "93", "26", "36", "3f", "f7", "cc", "34", "a5", "e5", "f1", "71", "d8", "31", "15"],
                        ["04", "c7", "23", "c3", "18", "96", "05", "9a", "07", "12", "80", "e2", "eb", "27", "b2", "75"],
                        ["09", "83", "2c", "1a", "1b", "6e", "5a", "a0", "52", "3b", "d6", "b3", "29", "e3", "2f", "84"],
                        ["53", "d1", "00", "ed", "20", "fc", "b1", "5b", "6a", "cb", "be", "39", "4a", "4c", "58", "cf"],
                        ["d0", "ef", "aa", "fb", "43", "4d", "33", "85", "45", "f9", "02", "7f", "50", "3c", "9f", "a8"],
                        ["51", "a3", "40", "8f", "92", "9d", "38", "f5", "bc", "b6", "da", "21", "10", "ff", "f3", "d2"],
                        ["cd", "0c", "13", "ec", "5f", "97", "44", "17", "c4", "a7", "7e", "3d", "64", "5d", "19", "73"],
                        ["60", "81", "4f", "dc", "22", "2a", "90", "88", "46", "ee", "b8", "14", "de", "5e", "0b", "db"],
                        ["e0", "32", "3a", "0a", "49", "06", "24", "5c", "c2", "d3", "ac", "62", "91", "95", "e4", "79"],
                        ["e7", "c8", "37", "6d", "8d", "d5", "4e", "a9", "6c", "56", "f4", "ea", "65", "7a", "ae", "08"],
                        ["ba", "78", "25", "2e", "1c", "a6", "b4", "c6", "e8", "dd", "74", "1f", "4b", "bd", "8b", "8a"],
                        ["70", "3e", "b5", "66", "48", "03", "f6", "0e", "61", "35", "57", "b9", "86", "c1", "1d", "9e"],
                        ["e1", "f8", "98", "11", "69", "d9", "8e", "94", "9b", "1e", "87", "e9", "ce", "55", "28", "df"],
                        ["8c", "a1", "89", "0d", "bf", "e6", "42", "68", "41", "99", "2d", "0f", "b0", "54", "bb", "16"],]
                                                                                                                                # Tableau de Substitution
        self.InvSubBytes =[["52", "09", "6a", "d5", "30", "36", "a5", "38", "bf", "40", "a3", "9e", "81", "f3", "d7", "fb"],
                           ["7c", "e3", "39", "82", "9b", "2f", "ff", "87", "34", "8e", "43", "44", "c4", "de", "e9", "cb"],
                           ["54", "7b", "94", "32", "a6", "c2", "23", "3d", "ee", "4c", "95", "0b", "42", "fa", "c3", "4e"],
                           ["08", "2e", "a1", "66", "28", "d9", "24", "b2", "76", "5b", "a2", "49", "6d", "8b", "d1", "25"],
                           ["72", "f8", "f6", "64", "86", "68", "98", "16", "d4", "a4", "5c", "cc", "5d", "65", "b6", "92"],
                           ["6c", "70", "48", "50", "fd", "ed", "b9", "da", "5e", "15", "46", "57", "a7", "8d", "9d", "84"],
                           ["90", "d8", "ab", "00", "8c", "bc", "d3", "0a", "f7", "e4", "58", "05", "b8", "b3", "45", "06"],
                           ["d0", "2c", "1e", "8f", "ca", "3f", "0f", "02", "c1", "af", "bd", "03", "01", "13", "8a", "6b"],
                           ["3a", "91", "11", "41", "4f", "67", "dc", "ea", "97", "f2", "cf", "ce", "f0", "b4", "e6", "73"],
                           ["96", "ac", "74", "22", "e7", "ad", "35", "85", "e2", "f9", "37", "e8", "1c", "75", "df", "6e"],
                           ["47", "f1", "1a", "71", "1d", "29", "c5", "89", "6f", "b7", "62", "0e", "aa", "18", "be", "1b"],
                           ["fc", "56", "3e", "4b", "c6", "d2", "79", "20", "9a", "db", "c0", "fe", "78", "cd", "5a", "f4"],
                           ["1f", "dd", "a8", "33", "88", "07", "c7", "31", "b1", "12", "10", "59", "27", "80", "ec", "5f"],
                           ["60", "51", "7f", "a9", "19", "b5", "4a", "0d", "2d", "e5", "7a", "9f", "93", "c9", "9c", "ef"],
                           ["a0", "e0", "3b", "4d", "ae", "2a", "f5", "b0", "c8", "eb", "bb", "3c", "83", "53", "99", "61"],
                           ["17", "2b", "04", "7e", "ba", "77", "d6", "26", "e1", "69", "14", "63", "55", "21", "0c", "7d"],]
        #----------------------------------------------------------------------------------------------------------------------------------------------------------------
        self.MixColumn = [[2, 3, 1, 1],
                          [1, 2, 3, 1],
                          [1, 1, 2, 3],
                          [3, 1, 1, 2]]
        
        self.InvMixColumn = [["0e", "0b", "0d", "09"],
                             ["09", "0e", "0b", "0d"],
                             ["0d", "09", "0e", "0b"],
                             ["0b", "0d", "09", "0e"]]

        self.Rcon = ["01", "02", "04", "08", "10", "20", "40", "80", "1b", "36", "6c", "d8", "ab", "4d", "9a"]

    def Conversion(self, Texte, key=0):
        """ Covertis chaque lettre du texte en hexadecimal."""
        Text_hex, base = [], self.Nbre_block * self.Nbre_block
        if type(Texte) == type([]) and type(Texte[1]) == type(1):
            self.Type_fichier = "image"
            for Nbre_dec in Texte:
                Text_hex.append(hex(Nbre_dec)[2:])
        elif type(Texte) == type(" "):
            self.Type_fichier = "texte"
            for Lettre in Texte:
                Nbre_ord = ord(Lettre)
                Text_hex.append(hex(Nbre_ord)[2:])
        if len(Text_hex) % base != 0 and key == 0: Text_hex += ["00"]*(base - len(Text_hex) % base)
        return Text_hex
        
    def Conversion_Inverse(self, Text_hex):
        """ Convertis chaque hexadecimal en lettre du texte."""
        Texte = []
        if Text_hex[-1] == "00":
            for i in range(len(Text_hex)-1, 0, -1):
                if Text_hex[i] == "00": del Text_hex[i]
                else: break
        for Val in Text_hex:
            Texte.append(int(Val, 16))
        TexCon = ""
        for i in Texte:
            TexCon += chr(i)
        Texte = TexCon
        return Texte
        
    def Substitution(self, Text_hex): # Première phase: S-Box/SubBytes
        """ Substitue chaque valeur avec le tableau S-Box. """
        for i in range(len(Text_hex)):
            x, y = Text_hex[i][0], Text_hex[i][1]
            if type(Text_hex[i]) != type(1): x, y = int(x, 16), int(y, 16)
            Text_hex[i] = self.SubBytes[x][y]
        return Text_hex
            
    def Substitution_Inverse(self, Text_hex): # Première phase: S-Box/InvSubBytes
        """ Substitue chaque valeur avec le tableau S-Box,
            Divise en plusieurs matrices 4x4."""
        for i in range(len(Text_hex)):
            Text_hex[i] = "0"*(2-len(Text_hex[i])) + Text_hex[i]
            x = int(Text_hex[i][0], 16)
            y = int(Text_hex[i][1], 16)
            xy = self.InvSubBytes[x][y]
            if type(Text_hex[i]) == type(" "):
                Text_hex[i] = xy
                continue
            x = int(xy[0], 16)
            y = int(xy[1], 16)
            Text_hex[i] = [x, y]
        return Text_hex

    def Décalage_de_ranger(self, Text_sub): # Deuxième phase: ShiftRows
        """ Prend en entrée une liste de valeur ( Text_sub )
            Décale les valeur en respectant la formule J(r, c) = J(r, (c-r)%4) avec 0 <= r, c <= 3 """
        i, j = 0, 0
        while i <= len(Text_sub):
            Fragm1 = Text_sub[i:i+16]
            Fragm2 = Text_sub[i:i+16]
            for k in range(1, len(Fragm1)):   # La Formule utilisée ici est une suite
                j = (j % 16 + 5) % 16         # J(0) = 0 et J(n+1) = ( J(n) % 16 + 5 ) % 16
                Fragm1[k] = Fragm2[j]
            Text_sub[i:i+16] = Fragm1
            j = 0
            i += 16
        return Text_sub

    def Décalage_de_ranger_Inverse(self, Text_sub): # Deuxième phase: InvShiftRows
        """ Prend en entrée une liste de valeur ( Text_sub )
            Décale les valeur en respectant la formule J(r, c) = J(r, (c-r+4)%4) avec 0 <= r, c <= 3"""
        i, j = 0, 0
        while i <= len(Text_sub):
            Fragm1 = Text_sub[i:i+16]
            Fragm2 = Text_sub[i:i+16]
            for k in range(1, len(Fragm1)):   # La Formule utilisée ici est une suite
                j = (j % 16 + 13) % 16         # J(0) = 0 et J(n+1) = ( J(n) % 16 + 13 ) % 16
                Fragm1[k] = Fragm2[j]
            Text_sub[i:i+16] = Fragm1
            j = 0
            i += 16
        return Text_sub

    def Corp_Galois_GF(self, binaire1, binaire2):
        """ Effectue la multiplication entre 2 nombres binaies. """
        def Reducteur(AB):
            """ Supprime les valeurs qui se repètent. """
            AC = []
            for i in range(len(AB)):
                if not(AB[i] in AC): AC.append(AB[i])
                else: del AC[AC.index(AB[i])]
            return sorted(AC, reverse=True)
        
        def Produit(binaire1="", binaire2=""):
            """ Prends 2 nombres binaires et renvoie leur produit.
                Texte mod P en binaire."""
            P = [8, 4, 3, 1, 0]  # Polynome irréductible(qui ne peut etre divisible par 1 et par lui-meme) ou standard en AES.
            if "1" not in binaire1 or "1" not in binaire2: return 0
            A, B = [], []
            for i in range(len(binaire1)):
                if binaire1[i] == "1": A.append(len(binaire1) - 1 - i)
            for i in range(len(binaire2)):
                if binaire2[i] == "1": B.append(len(binaire2) - 1 - i)
            AB, P1 = [], []
            for i in range(len(A)):
                for j in range(len(B)):
                    AB.append(A[i] + B[j])
            AB = Reducteur(AB)
            degre = AB[0] - P[0]
            while degre >= 0:
                for i in range(len(P)):
                    P1.append(P[i] + degre)
                AB += P1
                AB = Reducteur(AB)
                degre = AB[0] - P[0]
            R = ""
            for i in range(AB[0], -1, -1):
                if i in AB: R += "1"
                else: R += "0"
            return int(R)
        return Produit(binaire1, binaire2)

    def XOR(self, Data1, Data2):
        DataXored = ""
        if len(Data1) != len(Data2):
            Data1 = "0"*(len(Data2) - len(Data1)) + Data1
            Data2 = "0"*(len(Data1) - len(Data2)) + Data2
        for i in range(len(Data1)):
            if Data1[i] != Data2[i]:
                DataXored += "1"
            else: DataXored += "0"
        return DataXored

    def Mélange_de_Colonnes(self, Data_Mix): # Troisième Phase: MixColumn et InvMixColumn
        """ Prend en entrée une liste de valeurs ( Data_Mix ),
            Multiplie Data_Mix et self.MixColumn
            Renvoie en sortie une liste de valeur ( MixColRes ) """
        def Mélange_bloc_4(Data):
            """ Récupère en entrée un segmant de 4 blocs de Data_Mix et effectue la Multiplication """
            MixColumn, MixColRes = [], []
            for i in range(len(self.MixColumn)): MixColumn += self.MixColumn[i]
            i = 0
            while i < len(MixColumn):
                Val = 0
                for j in range(len(Data)):
                    Databin = bin(int(Data[j], 16))
                    MixColBin = bin(MixColumn[i])
                    ProduitBin = App.Corp_Galois_GF(Databin[2:], MixColBin[2:])
                    Xor = App.XOR(str(Val), str(ProduitBin))
                    Val = Xor
                    i += 1
                MixColRes.append(hex(int(Val, 2))[2:])
            return MixColRes

        Data_Mixed = []
        for i in range(0, len(Data_Mix), 4):
            Data_Mixed += Mélange_bloc_4(Data_Mix[i:i+4])
        return Data_Mixed

    def Mélange_de_Colonnes_Inverse(self, Data_Mix): # Troisième Phase: InvMixColumn
        """ Prend en entrée une liste de valeurs ( Data_Mix ) en hexadecimal,
            Multiplie Data_Mix et self.MixColumn
            Renvoie en sortie une liste de valeur ( MixColRes ) """
        def Mélange_bloc_4(Data):
            """ Récupère en entrée un segmant de 4 blocs de Data_Mix et effectue la Multiplication """
            InvMixColumn, MixColRes = [], []
            for i in range(len(self.InvMixColumn)): InvMixColumn += self.InvMixColumn[i]
            i = 0
            while i < len(InvMixColumn):
                Val = 0
                for j in range(len(Data)):
                    Databin = bin(int(Data[j], 16))
                    MixColBin = bin(int(InvMixColumn[i], 16))
                    ProduitBin = App.Corp_Galois_GF(Databin[2:], MixColBin[2:])
                    Xor = App.XOR(str(Val), str(ProduitBin))
                    Val = Xor
                    i += 1
                MixColRes.append(hex(int(Val, 2))[2:])
            return MixColRes

        Data_Mixed = []
        for i in range(0, len(Data_Mix), 4):
            Data_Mixed += Mélange_bloc_4(Data_Mix[i:i+4])
        return Data_Mixed

    def Diversification_cle(self, Word=[]): # Key Expension
        """ Duplique la clé de chiffrement en self.Nbre_Tour de clé. """
        k = 0
        Expended_key = Word
        def Substitution_Diver(Word0):
            for i in range(len(Word0)):  #------------------------------------------------------------------
                Word0[i] = "0"*(2-len(Word0[i])) + Word0[i]
                x = int(Word0[i][0], 16)
                y = int(Word0[i][1], 16)
                xy = self.SubBytes[x][y]     # ---------- Substitution de chaque élément de Word3
                x = hex(int(xy[0], 16))
                y = hex(int(xy[1], 16))
                Word0[i] = x + y[2:]   #-----------------------------------------------------------------
            return Word0
        
        while k < self.Nbre_Tour:
            KeyWord = []
            Word3 = Word[-4:]
            Word3 = Word3[1:] + [Word3[0]] # Prend la première valeur de la liste Word3 et l'envoie à la position
            Word3 = Substitution_Diver(Word3)
            Rcon = [self.Rcon[k]] + ["00"]*3
            for i in range(len(Word3)):
                Word3[i] = hex(xor(int(Word3[i], 16), int(Rcon[i], 16)))[2:] # Word3 xor self.Rcon[i]
            for j in range(self.Nbre_cle):
                if j != 0 and j % 4 == 0 and self.Nbre_cle == 8: Word3 = Substitution_Diver(Word3)
                for i in range(len(Word3)):
                    Word3[i] = hex(xor(int(Word3[i], 16), int(Word[j*4:(j+1)*4][i], 16)))[2:] # Word3 xor Word0
                KeyWord += Word3
            Word = KeyWord
            Expended_key += KeyWord
            k += 1
        return Expended_key

    def AddRoundKey(self, Message, Key): # Quatrième Phase: Somme de la clé et du texte
        """ Prend en entrée 2 valeurs ( Message, Key ) hexadecimales,
            Additionne Message et Key,
            Renvoie en sortie une valeur ( Mes_chiffré ) """
        Mes_chiffré, k = [], 0
        while k < len(Message):
            Mess = Message[k:k+16]
            for i in range(len(Mess)):
                a = int(Mess[i], 16)
                b = int(Key[i], 16)
                c = hex(xor(a, b))[2:] # la fonction xor prend 2 valeurs de n'importe quelle base et renvoie une valeur décimale
                if len(c) < 2: c = "0" + c
                Mes_chiffré.append(c)
            k += 16
        return Mes_chiffré

    def Chiffrement_Message(self, Message, Key):
        Key = App.Conversion(Key, 1)
        Key = App.Diversification_cle(Key)
        TailleMessage = 16 # 16 représente la taille de chaque bloc

        # --------- Initial Round ----------------------------------------
        Message = App.Conversion(Message)
        Message = App.AddRoundKey(Message, Key[:TailleMessage])  # AddRoundKey

        # --------- Round (1 - self.Nbre_Tour-1) ----------------------------------------
        block = TailleMessage
        for Round in range(1, self.Nbre_Tour):
            Message = App.Substitution(Message)          # SubBytes
            Message = App.Décalage_de_ranger(Message)       # ShiftRows
            Message = App.Mélange_de_Colonnes(Message)      # MixColumns
            Message = App.AddRoundKey( Message, Key [ block : TailleMessage + block ] )  # AddRoundKey
            block += TailleMessage
            
        # --------- Final Round (self.Nbre_Tour) ----------------------------------------
        Message = App.Substitution(Message)          # SubBytes
        Message = App.Décalage_de_ranger(Message)       # ShitRows
        Message = App.AddRoundKey( Message, Key [ block : TailleMessage + block ] ) # AddRoundKey
        Message = App.Conversion_Inverse(Message)
        return Message

    def Déchiffrement_Message(self, CypherTexte, Key):
        Key = App.Conversion(Key, 1)
        Key = App.Diversification_cle(Key)
        CypherTexte = App.Conversion(CypherTexte)
        TailleMessage = 16 # 16 représente la taille de chaque bloc
        block = 16 * ( self.Nbre_Tour + 1 )

        # --------- Final Round (self.Nbre_Tour) ----------------------------------------
        CypherTexte = App.AddRoundKey( CypherTexte, Key [ block - TailleMessage : block ] ) # AddRoundKey
        CypherTexte = App.Décalage_de_ranger_Inverse(CypherTexte)  # InvShiftRows
        CypherTexte = App.Substitution_Inverse(CypherTexte)     # InvSubBytes

        block -= TailleMessage
        # --------- Round(self.Nbre_Tour-1 - 1) ----------------------------------------
        for Round in range(self.Nbre_Tour - 1, 0, -1):
            CypherTexte = App.AddRoundKey( CypherTexte, Key [ block - TailleMessage : block ] )  # AddRoundKey
            CypherTexte = App.Mélange_de_Colonnes_Inverse(CypherTexte)                    # InvMixColumn
            CypherTexte = App.Décalage_de_ranger_Inverse(CypherTexte)                     # InvShiftRows
            CypherTexte = App.Substitution_Inverse(CypherTexte)                        # InvSubBytes
            block -= TailleMessage

        # --------- Initial Round ----------------------------------------
        CypherTexte = App.AddRoundKey( CypherTexte, Key [ block - TailleMessage : block ] )  # AddRoundKey
        Message = App.Conversion_Inverse(CypherTexte)
        return Message

    def Extraction_Fichier(self):
        Key = self.Chiffrement.get()
        if self.Var.get() == 1:
            filin = open(self.filename, 'rb')
            liste_donné, TailLine = [], []
            for Line in filin.readlines():
                Val_str = str(Line, encoding="utf-8")[:-2]
                liste_donné += [ord(i) for i in Val_str]
                TailLine += [len(Val_str)]
            filin.close()
            CypherTexte = App.Chiffrement_Message(liste_donné, Key)
            filin = open("FichierCrypté.txt", 'wb')
            TailLine[-1] += len(CypherTexte) - sum(TailLine)
            j = 0
            for i in TailLine:
                liste_donné = "".join(map(chr, CypherTexte[j:i+j])) + "\r\n"
                filin.write(bytes(liste_donné, encoding="utf-8"))
                j += i
            filin.close()
        elif self.Var.get() == 2:
            filin = open(self.filename, 'rb')
            liste_donné, TailLine = [], []
            for Line in filin.readlines():
                Val_str = str(Line, encoding="utf-8").replace('\r\n', "")
                if len(liste_donné) > 1:
                    if liste_donné[-1] in [10, 13]: TailLine[-1] = TailLine[-1] + len(Val_str)
                    else: TailLine += [len(Val_str)]
                else: TailLine += [len(Val_str)]
                liste_donné += [ord(i) for i in Val_str]
            filin.close()
            Message = App.Déchiffrement_Message(liste_donné, Key)
            filin = open("FichierDécrypté.txt", 'wb')
            j = 0
            for i in TailLine:
                liste_donné = "".join(map(chr, Message[j:i+j])) + '\r\n'
                filin.write(bytes(liste_donné, encoding="utf-8"))
                j += i
            filin.close()
        
    def CasTexte(self):
        self.Label6.config(text = " ")
        Message = self.Champ2.get("0.0", "end-1c")
        Key = self.Chiffrement.get()
        Error = " "
        if Key != "":
            if Message != "":
                if self.Var.get() == 1:
                    self.Debut = time.strftime("%H : %M : %S")
                    Message = App.Chiffrement_Message(Message, Key)
                    self.Champ3.insert("0.end", Message)
                    self.Fin = time.strftime("%H : %M : %S")
                    Error = "Chiffrement Réussi."
                elif self.Var.get() == 2:
                    self.Debut = time.strftime("%H : %M : %S")
                    Message = App.Déchiffrement_Message(Message, Key)
                    self.Champ3.insert("0.end", Message)
                    Error = "Déchiffrement Réussi."
                    self.Fin = time.strftime("%H : %M : %S")
            else:
                Error = "Saisissez un texte."
        else:
            Error = "Entrer un Mot de Pass."
        self.Label6.config(text = Error)

    def CasFichier(self):
        self.Label6.config(text = " ")
        Key = self.Chiffrement.get()
        Error = " "
        if Key != "":
            if self.filename != "":
                self.Debut = time.strftime("%H : %M : %S")
                App.Extraction_Fichier()
                self.Fin = time.strftime("%H : %M : %S")
                if self.Var.get() == 1:
                    self.Error = "Chiffrement Réussi."
                elif self.Var.get() == 2:
                    self.Error = "Déchiffrement Réussi."
            else:
                Error = "Téléchargez un fichier."
        else:
            Error = "Entrez un Mot de Pass."
        self.Label6.config(text = Error)
        
    def Générer_Clé_Chiffrement(self):
        bit = ""
        for i in range(128):
            bit += str(randint(0, 1))
            if len(bit) == 8:
                self.cle += chr(int(bit, 2))
                bit = ""
        pos = 0 # position du texte à insérer
        self.Champ1.insert("0.end", self.cle) # Insérer un texte (clé de chiffrement) dans la zone de texte
        App.Nbre_Bits()
        
    def browserFiles(self):
        self.filename = filedialog.askopenfilename(initialdir = "/", title = "Select a File", filetypes = ())
        if self.filename == "":
            self.Label3.config(text="Failled to Upload File!", fg="red")
        else:
            self.Label3.config(text="File Upload Successfully!", fg="green")
        
    def Buton_Radio(self):
        if self.Var.get() == 1:
            texte = "Chiffrer"
            self.Bouton3.config(state = NORMAL)
        elif self.Var.get() == 2:
            texte = "Déchiffrer"
            self.Bouton3.config(state = DISABLED)
            
        self.Label4.config(text = "Texte à " + texte)
        self.Bouton5.config(text = texte + " Texte", command = App.CasTexte)
        self.Bouton6.config(text = texte + " Fichier", command = App.CasFichier)

    def Nbre_Bits(self):
        Var, Nbre_bit = self.Chiffrement.get(), ""
        for i in Var:
            a = bin(ord(i))[2:]
            if len(a) < 8: a = "0"*(8-len(a)) + a
            Nbre_bit += a
        self.xVar.set(len(Nbre_bit))
        if len(Nbre_bit) <= 128: self.Nbre_Tour, self.Nbre_cle = 10, 4
        elif len(Nbre_bit) <= 192: self.Nbre_Tour, self.Nbre_cle = 12, 6
        elif len(Nbre_bit) <= 256: self.Nbre_Tour, self.Nbre_cle = 14, 8

    def Touche(self, event):
        App.Nbre_Bits()

    def Interface(self):
        fen = Tk()
        fen.title("Système AES")      # Donne le nom à la fenetre
        fen.geometry("555x630")    # Donne une dimension de la fenètre
        fen.resizable (width=False, height=False) # Fixe les dimensions de la fenetre
        frame = Frame(fen)
        frame.grid()
        Label1 = Label(frame, text = "Chiffrement Et Déchiffrement AES", font=("Times", 15, "bold", "roman"))
        Label1.grid(row = 1, column = 1, columnspan = 3,  padx = 5, pady = 5, sticky=W)

        # Créer des boutons radio
        self.Var = IntVar()
        self.Var.set(1)     # Pour cocher l'un des boutons radio
        Bouton1 = Radiobutton(frame, text = 'Chiffrer', variable = self.Var, value = 1, font=("Times", 12, "normal", "roman"), command=App.Buton_Radio)
        Bouton1.grid(row = 2, column = 1, padx = 5, pady = 5, sticky=W)
        Bouton2 = Radiobutton(frame, text = 'Déchiffrer', variable = self.Var, value = 2, font=("Times", 12, "normal", "roman"), command=App.Buton_Radio)
        Bouton2.grid(row = 2, column = 3, padx = 5, pady = 5, sticky=W)

        self.xVar = IntVar()
        self.xVar.set(len(self.Chiffrement))
        scaleHorz = Scale(frame, orient=HORIZONTAL, font=("Times", 12, "normal", "roman"), width=20, length=500, sliderrelief=RAISED, label="Taille de la clé de chiffrement.",
                          resolution=8, tickinterval=64, from_=0, to=260, bigincrement=20, relief="raised", variable=self.xVar, state="disabled")
        scaleHorz.grid(row=3, column=1, columnspan=3, padx=10)

        # Générer automatiquement une clé de chiffrement
        Label2 = Label(frame, text = "Clé de chiffrement et de déchiffrement.", font=("Times", 12, "normal", "roman"))
        Label2.grid(row = 4, column = 1, padx = 5, pady = 5, sticky=W)

        self.Chiffrement = StringVar()
        self.Champ1 = Entry(frame, textvariable = self.Chiffrement, width = 30, font=("Times", 12, "normal", "roman"))
        self.Champ1.focus_set()
        self.Champ1.bind("<KeyRelease>", App.Touche)
        self.Champ1.grid(row = 5, column = 1, padx = 5, pady = 5, sticky=W)
        
        self.Bouton3 = Button(frame, text = 'Générer une Clé', width = 13, font=("Times", 12, "normal", "roman"), command=App.Générer_Clé_Chiffrement)
        self.Bouton3.grid(row = 5, column = 3, padx = 5, pady = 5, sticky=W)

        # Zone de chargement de fichiers
        Label2 = Label(frame, text = "Choisissez un fichier", font=("Times", 12, "normal", "roman"))
        Label2.grid(row = 6, column = 1, padx = 5, pady = 5, sticky=W)
        self.Label3 = Label(frame, text = " "*35, font=("Times", 12, "normal", "roman"))
        self.Label3.grid(row = 6, column = 2, padx = 5, pady = 5, sticky=W)

        self.Bouton4 = Button(frame, text = 'Upload File', width = 10, font=("Times", 12, "normal", "roman"), command=App.browserFiles)
        self.Bouton4.grid(row = 6, column = 3, padx = 5, pady = 5, sticky=W)

        # Zone de saisie du Message
        self.Label4 = Label(frame, text = "Texte à chiffrer", font=("Times", 12, "normal", "roman"))
        self.Label4.grid(row = 7, column = 1, padx = 5, pady = 5, sticky=W)
        self.Champ2 = Text(frame, width = 65, height = 5, font=("Times", 12, "normal", "roman"))
        self.Champ2.focus_set()
        self.Champ2.grid(row = 8, column = 1, columnspan = 3, padx = 5, pady = 5)

        # Zone d'affichage du Résultat
        Label5 = Label(frame, text = "Résultat", font=("Times", 12, "normal", "roman"))
        Label5.grid(row = 9, column = 1, padx = 5, pady = 5, sticky=W)
        self.Champ3 = Text(frame, width = 65, height = 5, font=("Times", 12, "normal", "roman"))
        self.Champ3.focus_set()
        self.Champ3.grid(row = 10, column = 1, columnspan = 3, padx = 5, pady = 5)

        # Buton de chiffrement
        self.Label6 = Label(frame, text = "", font=("Times", 12, "normal", "roman"))
        self.Label6.grid(row = 11, column = 1, padx = 5, pady = 5, sticky=W)
        self.Bouton5 = Button(frame, text = 'Chiffrer Texte', width = 13, font=("Times", 12, "normal", "roman"))
        self.Bouton5.grid(row = 11, column = 2, padx = 5, pady = 5, sticky=W)
        self.Bouton6 = Button(frame, text = 'Chiffrer Fichier', width = 13, font=("Times", 12, "normal", "roman"))
        self.Bouton6.grid(row = 11, column = 3, padx = 5, pady = 5, sticky=W)
        App.Buton_Radio()

        fen.mainloop()

if __name__ == "__main__":
    App = System_AES()
    App.Interface()
