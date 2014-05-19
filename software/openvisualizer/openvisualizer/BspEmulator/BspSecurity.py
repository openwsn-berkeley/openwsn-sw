#!/usr/bin/python
# Copyright (c) 2010-2014, Regents of the University of California. 
# All rights reserved. 
#  
# Released under the BSD 3-Clause license as published at the link below.
# https://openwsn.atlassian.net/wiki/display/OW/License
import logging

from openvisualizer.SimEngine   import SimEngine
import BspModule

class BspSecurity(BspModule.BspModule):
    '''
    Emulates the 'security' BSP module
    '''
    
    def __init__(self,motehandler):
        
        # store params
        #self.engine          = SimEngine.SimEngine()
        self.motehandler     = motehandler
                
        # initialize the parent
        BspModule.BspModule.__init__(self,'BspSecurity')
    
    #======================== public ==========================================
    
    #=== commands
    
    def cmd_init(self):
        '''emulates
           void security_init()'''
        
        # log the activity
        if self.log.isEnabledFor(logging.DEBUG):
            self.log.debug('cmd_init')
        
        # remember that module has been intialized
        self.isInitialized = True
    
    def cmd_decrypt(self,*args):
        '''security_decrypt'''
        print args
    #======================== private =========================================