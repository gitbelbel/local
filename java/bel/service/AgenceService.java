/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.service;

import java.util.List;
import bel.jpa.Agences;
import java.util.ArrayList;
/**
 *
 * @author Administrateur
 */
public interface AgenceService  {
          static final long serialVersionUID = 1L;

    public List<Agences> findAll();    
    public ArrayList fidAllCombo();

    
}
