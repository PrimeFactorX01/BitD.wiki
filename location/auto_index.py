#! /usr/bin/env python3

""" Generate and print index file for Locations"""

import os
import textwrap

class Location:
    """ Location and Blurb """
    baseUrl = "Locations#"

    def __init__(self, name: str, district: str, ):
        self.name = name
        self.district = district
        self.blurb = list()
        self.anchor = "Locations#" + district.replace(' ', '-').lower()

    def to_asciicode(self):
        string = '\n\n== ' + self.name + "\n\n"
        string += "\n".join(self.blurb)
        # string +=  "(link:" + Character.baseUrl + self.filename + "[Read more])\n"
        string += "\n\nlocated in link:" + self.anchor + "[" + self.district + "]"

        return string
    def get_sort_key(self) -> str:
        key = self.name.lower()

        if key[0:4] == "the ":
            key = key[4:]

        return key

def main():

    names = parse_files("Locations.asciidoc")
    print_npcs(names)

def get_filenames():
    return os.listdir('npc')

def print_npcs(locations: list):

    preamble = textwrap.dedent("""\
    = Notable Locations
    :showtitle!:
    :toc: macro
    :idprefix:

    toc::[]
    """)

    with open('Notable-Locations.asciidoc', 'w') as file:

        file.write(preamble)

        for location in locations:
            if location.name == "":
                continue
            file.write(location.to_asciicode())

#def see_entry(name:str, other_name: str, link: str) -> Character:
#
#    anchor = Character.baseUrl + "Non-Player-Characters#" + link.replace(' ', '-').lower()
#    blurb = {"see: " + anchor + '[' + name + ']\n',}
#    alias = Character(other_name, blurb, link)
#
#    return alias



def parse_files(filename: str) -> list:

    locations = []
    notable = False

    path = "" + filename
    with open(path, 'r') as file:
        new_loc = Location("","")
        district = ""
        for line in file:
            if line[0:3] == "== ":
                district = line[2:].strip()
                notable = False
            elif line[0:3] == "===":
                notable = True
            elif line[-3:] == "::\n" and notable:
                locations.append(new_loc)
                new_loc = (Location(line[:-3].strip(), district))
            elif notable:
                new_loc.blurb.append(line.strip())





    list.sort(locations, key= lambda x:x.get_sort_key())
    return locations




if __name__ == '__main__':
    main()
