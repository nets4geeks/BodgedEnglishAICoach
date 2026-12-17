

import logging

import utl
import inf
import llm

def printTopics(config):
    arr = utl.getFolder(config['grammar'])
    sn = ""
    for index, value in enumerate(arr):
        sn = sn + "["+str(index)+"] "+str(value)+"   "

    inf.show("Grammar topics", "", str(len(arr)), sn, config['textTemplate'])

    return arr

def prepare(name,config):
    logging.info("loads grammar spot from "+name )
    config['spotName'] = name
    config['grammarSpot'] = utl.readFile(config['grammar']+"/"+name)
    logging.info("preparing test...")
    config['grammarTest'] = llm.ask(config['grammarTemplate'],config)


def questions(config):

    rez = ""
    i = 1
    for qa in config['grammarTest']['questions']:
        rez += str(i)+". "+ qa['question']+"\n"
        i +=1

    inf.show("Test", "", config['spotName'], rez, config['textTemplate'])


def keys(config):

    rez = ""
    i = 1
    for qa in config['grammarTest']['questions']:
        rez += str(i)+". "+ qa['right']+"\n"
        i +=1

    inf.show("Keys", "", config['spotName'], rez, config['textTemplate'])


def spot(config):
    inf.show("Grammar spot", "", config['spotName'], config['grammarSpot'], config['textTemplate'])
