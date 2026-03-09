/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.dao;

import bel.jpa.Agences;
import java.util.ArrayList;
import java.util.List;

/**
 *
 * @author Administrateur
 */
public interface AgenceDAO {
    public List<Agences> fidAll();
    public ArrayList fidAllCombo();
}
