/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.service;

import java.util.List;
import bel.jpa.Instances;

/**
 *
 * @author Administrateur
 */
public interface InstanceService {
    public List<Instances> findAll(); 
}
