// Helpers to build a new 3D place quickly (same as in wood.js, now shared). begin(colour) -> scene and kit; plane, glow, lights; R = rectangle.
import * as THREE from 'three';
import { kit, sheet, blots } from '/look-test/room.js';
export { THREE, kit, sheet, blots };
export const R = (w, h, x = 0, y = 0) => [[x - w / 2, y - h / 2], [x + w / 2, y - h / 2], [x + w / 2, y + h / 2], [x - w / 2, y + h / 2]];
export const lam = (map, o = {}) => new THREE.MeshLambertMaterial({ map, ...o }), basic = color => new THREE.MeshBasicMaterial({ color }), clear = map => new THREE.MeshLambertMaterial({ map, transparent: true, alphaTest: .4 });
export const plane = (sc, w, h, m, x, y, z, ry = 0, rx = 0) => { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); p.position.set(x, y, z); p.rotation.set(rx, ry, 0); p.receiveShadow = true; sc.add(p); return p; };
const halo = (r, a) => sheet(128, 128, c => { const g = c.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, `rgba(${r},${a})`); g.addColorStop(.3, `rgba(${r},${a * .4})`); g.addColorStop(1, `rgba(${r},0)`); c.fillStyle = g; c.fillRect(0, 0, 128, 128); });
export const glow = (sc, r, a, x, y, z, s) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo(r, a), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); m.scale.set(s, s, 1); m.position.set(x, y, z); sc.add(m); return m; };
export const lights = (scene, sky, ground, h, col, s, x, y, z) => { const hemi = new THREE.HemisphereLight(sky, ground, h), sun = new THREE.DirectionalLight(col, s); sun.position.set(x, y, z); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); Object.assign(sun.shadow.camera, { left: -5, right: 5, top: 5, bottom: -4, near: 1, far: 24 }); sun.shadow.bias = -.003; scene.add(hemi, sun, sun.target); return [hemi, sun]; };
export const begin = bg => { const scene = new THREE.Scene(); scene.background = new THREE.Color(bg); return { scene, k: kit(scene) }; };
export const spot = (scene, col, s, x, y, z, far = 8) => { const p = new THREE.PointLight(col, s, far, 1.4); p.position.set(x, y, z); scene.add(p); return p; };
